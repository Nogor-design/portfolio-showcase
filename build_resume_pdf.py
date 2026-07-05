import sys, subprocess, pathlib, markdown

CSS = """
@page { size: Letter; margin: 0.55in 0.6in; }
* { box-sizing: border-box; }
body {
  font-family: "Calibri","Segoe UI",Arial,sans-serif;
  font-size: 10.3pt; line-height: 1.34; color: #1a1a1a; margin: 0;
}
h1 { font-size: 21pt; margin: 0 0 2px 0; color: #0f2c4d; letter-spacing: .3px; }
h1 + p strong { color: #2a6099; }
h1 + p { margin: 0 0 4px 0; font-size: 10.6pt; }
h2 {
  font-size: 11pt; text-transform: uppercase; letter-spacing: 1px;
  color: #0f2c4d; border-bottom: 1.5px solid #2a6099;
  padding-bottom: 2px; margin: 13px 0 6px 0;
}
h3 { font-size: 10.6pt; margin: 9px 0 1px 0; color: #14365c; }
h3 + em, h3 + p em { color: #555; }
p { margin: 2px 0; }
em { font-style: italic; color: #444; }
strong { color: #14365c; }
ul { margin: 3px 0 6px 0; padding-left: 17px; }
li { margin: 1.5px 0; }
hr { border: none; border-top: 1px solid #d6dde6; margin: 7px 0; }
a { color: #2a6099; text-decoration: none; }
/* contact line under headline */
h1 + p + p { font-size: 9.4pt; color: #444; }
"""

def build(md_path: pathlib.Path, chrome: str):
    html_body = markdown.markdown(md_path.read_text(encoding="utf-8"),
                                  extensions=["extra", "sane_lists"])
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html_body}</body></html>"
    html_path = md_path.with_suffix(".html")
    html_path.write_text(html, encoding="utf-8")
    pdf_path = md_path.with_suffix(".pdf")
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True)
    print(f"OK {pdf_path.name}  ({pdf_path.stat().st_size//1024} KB)")

if __name__ == "__main__":
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    here = pathlib.Path(__file__).parent
    for name in ["Eric_Irwin_Resume_AI_Lab.md", "Eric_Irwin_Resume_Enterprise.md"]:
        build(here / name, chrome)
