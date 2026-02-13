# Malaysia Palm Oil Research Resources

Consolidated repository of Malaysian palm oil agriculture research data.

## Structure

### soil-series/
Malaysian soil series profiles — 100 series in `series/`, 54 in `series_new/`.
Includes classification data, physical/chemical properties, and land suitability assessments.
Reference PDFs in `resources/` are excluded from git (172MB).

### pnd/
Oil palm pests and diseases database — 25 pests, 19 diseases.
Markdown profiles with identification, symptoms, lifecycle, and management strategies.

### weeds/
Malaysian palm plantation weeds — 34 species.
Detailed profiles including taxonomy, distribution, and control methods.

### mills/
Malaysian palm oil mills — 15 extracted JSON datasets, 12 state-level markdown documents.
Includes extraction scripts, cross-referencing tools, and company supply chain data.
Downloaded PDFs in `downloaded_pdfs/` are excluded from git (28MB).

## Notes

- Large binary files (PDFs) are excluded via `.gitignore` to keep the repo lightweight
- Original source directories are preserved separately
- All markdown, JSON, and Python files are tracked
