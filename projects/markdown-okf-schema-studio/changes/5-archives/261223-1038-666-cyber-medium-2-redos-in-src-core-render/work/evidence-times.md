# Time of each row of the table of scans, base b25bc32e and head

Node v24, Windows 11, one run each, other work running on the machine. Script: `scratch/rows.cjs`.
A first base run under a heavier load gave about twice the base times (10.9 s to 17.8 s).

| row | input size | base | head |
| --- | --- | --- | --- |
| 8e8f504f | 100000 | 13 ms | 15 ms |
| 68f9e04e | 12000 | 4987 ms | 5 ms |
| dd2d5a9d | 100000 | 5171 ms | 6 ms |
| 1b462282 | 100000 | 7142 ms | 1 ms |
| 6af508da | 100000 | 6133 ms | 0 ms |
| 89ad99ea | 60000 | 5844 ms | 0 ms |
| eac5676d | 100000 | 4922 ms | 0 ms |
| 97a21950 | 100000 | 5249 ms | 0 ms |
| 0d104bd1 | 60000 | 4595 ms | 8 ms |
| 7cd9013e head | 100000 | 7019 ms | 1 ms |
| 7cd9013e whole | 450000 | 5299 ms | 2 ms |
| 5e9de338 stars | 30 | 4852 ms | 1 ms |
| 5e9de338 class | 27 | 4059 ms | 0 ms |
| detailsClose | 20000 | 4738 ms | 8 ms |
| noteWrapped | 20000 | 4767 ms | 120 ms |
| kbd | 20000 | 4006 ms | 6 ms |
| span | 20000 | 5340 ms | 6 ms |
| div admonition | 40000 | 4411 ms | 0 ms |
