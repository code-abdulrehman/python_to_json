# PDF to JSON Converter

A Python tool that extracts Quranic verse data from PDF files and converts it to structured JSON format.

## Features

- Extracts surah and verse information from PDF
- Counts words and letters for each verse
- Generates structured JSON output with surah metadata
- Handles multiple surahs with proper organization

## Usage

```bash
python app.py
```

## Output

The script processes `Letters-and-Word-Count-of-The-Entire-Quran.pdf` and generates `quran_data.json` with the following structure:

```json
{
  "surahs": [
    {
      "folder_id": 1,
      "surah_id": "001",
      "verse_count": 7,
      "total_words": 29,
      "total_letters": 139,
      "verses": [
        {
          "verse_id": 1,
          "verse_words": 4,
          "verse_letters": 19
        }
      ]
    }
  ]
}
```

## Requirements

- Python 3.x
- PyPDF2
- Standard library modules (json, re)
