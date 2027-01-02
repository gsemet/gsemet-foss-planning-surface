# Data files

## csv

```vega-lite
data: {url: "data/sales.csv"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## tsv

```vega-lite
data: {url: "data/sales.tsv"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## json

```vega-lite
data: {url: "data/sales.json"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## missing

```vega-lite
data: {url: "data/none.csv"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## remote

```vega-lite
data: {url: "https://example.com/x.csv"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## outside

```vega-lite
data: {url: "../outside.csv"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## absolute

```vega-lite
data: {url: "C:/Windows/win.ini"}
mark: bar
encoding:
  x: {field: region, type: nominal}
  y: {field: revenue, type: quantitative}
```

## chart file

```{vega-lite} charts/sales.vl.json
:alt: Sales by month
:width: 60%
:caption: Sales from a chart file
:label: sales
```

See {ref}`sales` and {numref}`sales`.

![Image link chart](charts/sales.vl.json)

![Missing chart](charts/none.vl.json)

```{vega} charts/full.vg.json
:caption: Full Vega file
```

![Vega link](charts/full.vg.json)
