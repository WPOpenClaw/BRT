# BRT Paper — LaTeX build targets
# Usage: make          (build all papers)
#        make main     (just the CQG submission)
#        make clean    (remove build artifacts)

.PHONY: all main full supplementary empirical clean

PDFLATEX = pdflatex -interaction=nonstopmode -halt-on-error

all: main full supplementary empirical

main: bounded_resonance_theory.pdf
full: bounded_resonance_theory_FULL.pdf
supplementary: brt_supplementary.pdf
empirical: empirical_tests.pdf

%.pdf: %.tex
	$(PDFLATEX) $<
	$(PDFLATEX) $<

clean:
	rm -f *.aux *.out *.toc *.log *.fdb_latexmk *.fls *.synctex.gz *.bbl *.blg
