# Provenance

`prc_hicp_minr-food.tsv.gz` (sha256 39105a5195a9c2f07302d22b04954ae608c6603eb6b0fdea328549ca149f9c4a): an extract from Eurostat's table "Harmonised index of consumer prices, monthly index" (prc_hicp_minr, https://doi.org/10.2908/PRC_HICP_MINR), taken from its API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`: 16 food products, 2015 = 100, from January 2015 to November 2026. It is a snapshot; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: turned into one row per country and month from January 2017, when most products start; each index set to 100 for the average of 2019; older make-ups of the EU and euro area, and Georgia and Kosovo (no figures for 2019), left out; Greece coded GR.
