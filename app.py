import PyPDF2
import json
import re

def extract_data_from_pdf(pdf_path):
    data = {"surahs": []}
    current_surah = None

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text = page.extract_text()
            lines = text.splitlines()

            for line in lines:
                # Match surah_id, verse_id, words, letters
                match = re.match(r"^\s*\d+\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", line)
                if match:
                    surah_id_num = int(match.group(1))  # Surah number (integer)
                    verse_id = int(match.group(2))      # Verse number
                    verse_words = int(match.group(3))   # Words
                    verse_letters = int(match.group(4)) # Letters

                    # Start a new surah if different
                    if current_surah is None or current_surah["folder_id"] != surah_id_num:
                        if current_surah:
                            data["surahs"].append(current_surah)

                        current_surah = {
                            "folder_id": surah_id_num,
                            "surah_id": str(surah_id_num).zfill(3),  # zero-padded
                            "verse_count": 0,
                            "total_words": 0,
                            "total_letters": 0,
                            "verses": []
                        }

                    # Update surah totals
                    current_surah["verse_count"] += 1
                    current_surah["total_words"] += verse_words
                    current_surah["total_letters"] += verse_letters

                    # Add verse info
                    current_surah["verses"].append({
                        "verse_id": verse_id,
                        "verse_words": verse_words,
                        "verse_letters": verse_letters
                    })

        # Append the last surah
        if current_surah:
            data["surahs"].append(current_surah)

    return data


def save_json(data, json_file):
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


# Main
if __name__ == "__main__":
    pdf_path = "Letters-and-Word-Count-of-The-Entire-Quran.pdf"
    json_file = "quran_data.json"

    extracted_data = extract_data_from_pdf(pdf_path)
    save_json(extracted_data, json_file)
    print("Data extracted and saved to JSON.")
