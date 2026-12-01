$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
& python prepare_cje_sources.py
if ($LASTEXITCODE -ne 0) { throw 'Source preparation failed.' }
New-Item -ItemType Directory -Force -Path 'build' | Out-Null
function Run-TeX {
    & xelatex -interaction=nonstopmode -halt-on-error -synctex=1 -output-directory=build main.tex
    if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX failed. See build/main.log.' }
}
Run-TeX
Copy-Item -LiteralPath 'references_cje.bib','cjereport.bst' -Destination 'build' -Force
Push-Location -LiteralPath 'build'
try {
    & bibtex main
    if ($LASTEXITCODE -ne 0) { throw 'BibTeX failed. See build/main.blg.' }
} finally { Pop-Location }
Run-TeX
Run-TeX
Write-Output 'Built: build/main.pdf'
