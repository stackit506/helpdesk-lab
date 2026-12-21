# Campus Computer Lab Help Desk: Lab Report
Name: ___Muhammad Tayyab___  Roll no: 616286______  Class: 2K26-CS16

## 1. Design and why I chose it
A single HTML page with one stylesheet, a CSV file, an SQLite database and a console Python program. None of them needs extra libraries or a paid service, so the lab staff can run them on any lab PC. The page shows the reporting steps first, with a separate urgent-safety box. It does not collect data, so no personal records are stored.

## 2. Browser evidence
**200 (success):** `GET /style.css` returns 200. The server found the file and sent it.

![200 request](shot200.png)

**404 (not found):** Request: `http://localhost:8000/missing-logo.png`, a file that does not exist.

![404 request](shot404.png)

A 404 does not mean the server is down. The server received the request and replied that this one file was not found. If the server were down, there would be no HTTP status at all, only a "connection refused" or "site can't be reached" error.

## 3. Data cleaning decisions and query results
| Problem | Decision | Reason |
|---|---|---|
| Spaces around " desktop " (D202) | Removed | Extra spaces make equal values look different |
| Capitals: desktop, active, printer, LAPTOP | Changed to Desktop, Active, Printer, Laptop | One spelling gives correct counts and searches |
| Missing status (second D203 row) | Not guessed; used Repair from the other D203 row | Same ID, type and location |
| Repeated ID D203 | Kept one row (the complete one) | An ID must identify one device. Staff should confirm no second printer has this label |

The data went from 7 rows to 6. `device_id` is the primary key in the database, so a repeated ID is rejected.

| Question | Result |
|---|---|
| Which devices need repair? | D203 Printer (Lab A); D206 Desktop (Bilal) |
| How many devices per status? | Active 3, Repair 2, Spare 1 |
| Which spare devices can we lend? | D205 Router (Store) |

## 4. Program test cases
My own feature is **multiple backup copies**: the program multiplies the size by the number of copies before checking space and time.

| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 3 files: 100, 200, 300 MB; 2 GB; 50 Mbps; 2 copies | 1200 MB, fits, 848 MB free, 192 s | 1200.00 MB, fits, 848.00 MB free, 192.0 s |
| Invalid | 2 files; first size -5 | Rejected and asked again | "The value must be greater than 0." and asked again |
| Too big | 1 file of 2000 MB; 1 GB; 100 Mbps; 1 copy | Does not fit, 976 MB short, 160 s | Does not fit, 976.00 MB short, 160.0 s |

Working for the normal case: 600 x 2 = 1200 MB; 2 x 1024 = 2048 MB; (1200 x 8) / 50 = 192 s.

## 5. Cloud and virtual machine plan
| Item | Where | Service model | Why |
|---|---|---|---|
| Working CSV and database | Local lab PC | Not hosted | Works without internet; staff control it |
| Backup copy of records | Google Drive or other approved storage | SaaS | Survives failure of the lab PC |
| Code and version history | GitHub | SaaS | Sharing and review |
| Linux practice | Ubuntu in VirtualBox on a lab PC | Not hosted (a cloud VM would be IaaS) | Mistakes stay inside the VM; snapshots can restore it |

**View-only test (TO DO, then rewrite as done):** share `devices_clean.csv` as Viewer, check it, then remove the access.**View-only test:** I shared devices_clean.csv as Viewer, then removed the access.

![shared](shared.png) ![removed](removed.png)

| Risk | How to reduce it |
|---|---|
| Wrong people can open the backup | Share with named accounts only, view-only, and review access monthly |
| Account stolen | Strong unique password and two-factor authentication |
| Backup missing or out of date when needed | Back up weekly and test a restore |

## 6. Problem, solution and improvement
**Problem:** I was seeing D203 twice and in that one row was showing no status. If I had deleted a row blindly then information could have been lost. **Solution:** I checked both rows and compared them, and keep the complete one and I recorded the assumption. **Improvement:** Add a report form that saves tickets in the database, with a date and status for each.
