# Burnley home win drought mug

A mobile-friendly counter that updates every day and resets after Burnley win a home match. It uses football-data.org's match API via GitHub Actions (the API key stays private). The QR code can stay on the mug permanently once the site is published.

## Publish (one-time setup)
1. Create a free API key at https://www.football-data.org/client/register . Check that your plan supports Burnley matches in the Championship and the relevant historical season.
2. Create a **public** GitHub repository, and upload **all files**, including `.github/workflows/update.yml`, keeping the folder structure.
3. In repository **Settings > Secrets and variables > Actions**, add repository secret `FOOTBALL_DATA_TOKEN` with your API key.
4. In **Actions > Update Burnley counter > Run workflow**, run the updater. It will create `last-win.json` from real results. If the API doesn't return enough historical data, the workflow fails safely rather than showing a made-up number.
5. In **Settings > Pages**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`. Wait for the public URL, typically `https://YOURNAME.github.io/REPO/`.
6. Open the site and check the displayed date/opponent against match results.
7. Make a QR code for that **final public URL** using a QR generator, and send the QR image to your mug printer. **Do not print until the URL is final and tested on a phone.**

## Important
- This package is not hosted yet. There is no usable QR target until you publish it.
- The updater runs twice a day, so the result may lag behind a match. The displayed day count itself advances daily.
- Football-data.org API coverage, historical limits and competition availability depend on the account. If it cannot retrieve a confirmed home win, it leaves the counter unset rather than inventing a date.
- GitHub scheduled workflows can be delayed or disabled in inactive repositories; manually run the workflow if needed.
- Only competitive results in the API are considered; penalty shootout wins after a drawn match are not counted as home wins.
