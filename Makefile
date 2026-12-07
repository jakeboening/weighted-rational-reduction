.PHONY: all clean

all: Weighted_Rational_Reduction_Preprint.pdf

workflow.pdf: workflow.svg
	rsvg-convert -f pdf -o $@ $<

Weighted_Rational_Reduction_Preprint.pdf: wrr_preprint.tex wrr_refs.bib workflow.pdf
	pdflatex -interaction=nonstopmode -halt-on-error wrr_preprint.tex
	bibtex wrr_preprint
	pdflatex -interaction=nonstopmode -halt-on-error wrr_preprint.tex
	pdflatex -interaction=nonstopmode -halt-on-error wrr_preprint.tex
	cp wrr_preprint.pdf $@

clean:
	rm -f wrr_preprint.aux wrr_preprint.bbl wrr_preprint.blg wrr_preprint.log \
	      wrr_preprint.out wrr_preprint.pdf workflow.pdf
