# Needs rsvg-convert on PATH (macOS: brew install librsvg). Python packages: make venv
# Uses .venv/bin/python when the venv exists, else python3. Override with make PY=...
PY ?= $(shell [ -x .venv/bin/python ] && echo "$$PWD/.venv/bin/python" || echo python3)
OUT ?= out

.PHONY: venv test check export preview sample volts-cal all clean
venv:             ## create .venv and install requirements.txt
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
test:             ## fast unit tests (runcheck pass/fail logic)
	"$(PY)" -m unittest discover -v tests
check:            ## label-clearance test: fails (exit 1) if any gap < 4 design units; about 1 minute
	cd gen && "$(PY)" runcheck.py
export:           ## green/ + white/ + CSV + README + zip in $(OUT)/
	cd gen && "$(PY)" export.py "$(CURDIR)/$(OUT)" --zip
preview: export   ## $(OUT)/preview.png with needles placed from the CSV
	cd gen && "$(PY)" preview.py "$(CURDIR)/$(OUT)"
sample: export    ## docs/images/threeup-sample.png for the README (needles from the CSV)
	cd gen && "$(PY)" readme_sample.py "$(CURDIR)/$(OUT)" "$(CURDIR)/docs/images/threeup-sample.png"
volts-cal:        ## battery volts Range from two readings: make volts-cal B1=12.5 P1=4.0 B2=13.91 P2=4.4
	cd gen && "$(PY)" volts_cal.py $(B1) $(P1) $(B2) $(P2)
all: test check preview
clean:
	rm -rf $(OUT)
