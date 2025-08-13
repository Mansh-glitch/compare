# pdf_compare/backend/app/core/comparator.py
import fitz  # PyMuPDF
import hashlib
import json
import argparse
import sys
from datetime import datetime, timezone
import os

def extract_block_data(pdf_path: str) -> list[dict]:
    """
    Extracts text blocks from a PDF, including their content, bounding box, and page number.
    """
    try:
        doc = fitz.open(pdf_path)
        blocks_data = []
        for page_num, page in enumerate(doc):
            blocks = page.get_text("blocks")
            for block in blocks:
                # block[:4] is the bbox, block[4] is the text
                bbox = block[:4]
                text = block[4].strip()
                if text:
                    sanitized_text = ' '.join(text.replace('\n', ' ').split())
                    blocks_data.append({
                        "text": sanitized_text,
                        "bbox": bbox,
                        "page": page_num  # 0-indexed page number
                    })
        doc.close()
        return blocks_data
    except Exception as e:
        print(f"Error processing {pdf_path}: {e}", file=sys.stderr)
        # In a web app context, we should raise the exception to be caught by Flask
        raise e

def hash_block_text(block_text: str) -> str:
    """Creates a SHA-256 hash for a given block's text."""
    return hashlib.sha256(block_text.encode('utf-8')).hexdigest()

def compare_documents(file1_path: str, file2_path: str) -> dict:
    """
    Compares two documents and identifies added, deleted, and moved text blocks.
    
    Returns:
        A dictionary with comparison results, including bounding boxes for changes.
    """
    blocks1 = extract_block_data(file1_path)
    blocks2 = extract_block_data(file2_path)

    hashes1 = [hash_block_text(b['text']) for b in blocks1]
    hashes2 = [hash_block_text(b['text']) for b in blocks2]

    map_hash_to_block1 = {h: b for h, b in zip(hashes1, blocks1)}
    map_hash_to_block2 = {h: b for h, b in zip(hashes2, blocks2)}
    
    map_hash_to_index1 = {h: i for i, h in enumerate(hashes1)}
    map_hash_to_index2 = {h: i for i, h in enumerate(hashes2)}

    set_hashes1 = set(hashes1)
    set_hashes2 = set(hashes2)

    added_hashes = set_hashes2 - set_hashes1
    deleted_hashes = set_hashes1 - set_hashes2
    common_hashes = set_hashes1 & set_hashes2

    changes = []
    summary = {"added": 0, "deleted": 0, "moved": 0, "unchanged": 0}

    for h in deleted_hashes:
        block = map_hash_to_block1[h]
        changes.append({
            "type": "deleted",
            "content": block['text'],
            "original_position": map_hash_to_index1[h] + 1,
            "bbox": block['bbox'],
            "page": block['page'] + 1 # Convert to 1-based index for frontend
        })
        summary["deleted"] += 1
        
    for h in added_hashes:
        block = map_hash_to_block2[h]
        changes.append({
            "type": "added",
            "content": block['text'],
            "new_position": map_hash_to_index2[h] + 1,
            "bbox": block['bbox'],
            "page": block['page'] + 1 # Convert to 1-based index for frontend
        })
        summary["added"] += 1

    for h in common_hashes:
        original_pos_index = map_hash_to_index1[h]
        new_pos_index = map_hash_to_index2[h]
        
        if original_pos_index != new_pos_index:
            block1 = map_hash_to_block1[h]
            block2 = map_hash_to_block2[h]
            changes.append({
                "type": "moved",
                "content": block1['text'],
                "original_position": original_pos_index + 1,
                "new_position": new_pos_index + 1,
                # Provide bbox for both original and new locations
                "bbox_original": block1['bbox'],
                "page_original": block1['page'] + 1,
                "bbox_new": block2['bbox'],
                "page_new": block2['page'] + 1
            })
            summary["moved"] += 1
        else:
            summary["unchanged"] += 1

    result = {
        "metadata": {
            "file1_name": os.path.basename(file1_path),
            "file2_name": os.path.basename(file2_path),
            "comparison_timestamp": datetime.now(timezone.utc).isoformat()
        },
        "summary": {
            "blocks_file1": len(blocks1),
            "blocks_file2": len(blocks2),
            **summary
        },
        "changes": sorted(changes, key=lambda x: x.get('new_position', x.get('original_position', 0)))
    }
    
    return result

def main():
    parser = argparse.ArgumentParser(description='Compare two PDF files and output a JSON diff.')
    parser.add_argument('file1', type=str, help='The path to the original PDF file.')
    parser.add_argument('file2', type=str, help='The path to the modified PDF file.')
    args = parser.parse_args()
    comparison_result = compare_documents(args.file1, args.file2)
    print(json.dumps(comparison_result, indent=2))

if __name__ == '__main__':
    main()