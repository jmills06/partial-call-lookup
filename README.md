# Partial call lookup

Type the pieces of a callsign you heard and get ranked suggestions. One file, `index.html`, no build step.

No station data belongs in this repo. Net history and roster files are loaded in the page and stay in that
browser's local storage. The page's security policy only lets it contact its own site, to read the FCC list.
The QRZ link opens the one call you click.

Other pages on the same `github.io` address share the same browser storage, so only publish pages you trust there.

## FCC list

`data/fcc.txt` holds active licenses in MI, OH, IN, IL and WI: call, name, town and state, from public FCC data.
To refresh it, download https://data.fcc.gov/download/pub/uls/complete/l_amat.zip and run:

    python3 scripts/build_fcc.py l_amat.zip data/fcc.txt
