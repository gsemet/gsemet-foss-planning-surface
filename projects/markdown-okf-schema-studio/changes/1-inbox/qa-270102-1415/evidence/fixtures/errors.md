# Vega errors

## bad json data, vega-lite

```vega-lite
data: {url: "data/bad.json"}
mark: bar
encoding:
  x: {field: region, type: nominal}
```

## bad json data, vega

```vega
{"width":200,"height":80,"data":[{"name":"t","url":"data/bad.json"}],"marks":[{"type":"symbol","from":{"data":"t"}}]}
```

## unknown mark type

```vega
{"width":200,"height":80,"marks":[{"type":"nosuchmark"}]}
```

## unknown function

```vega
{"width":200,"height":80,"signals":[{"name":"s","update":"nosuch(1)"}]}
```

## unknown scale

```vega
{"width":200,"height":80,"axes":[{"orient":"bottom","scale":"nope"}]}
```

## unknown transform

```vega
{"width":200,"height":80,"data":[{"name":"t","values":[1],"transform":[{"type":"nosuch"}]}]}
```

## 17 files

```vega
{"width":300,"height":60,"data":[{"name":"d1","url":"data/f1.csv","format":{"type":"csv"}},{"name":"d2","url":"data/f2.csv","format":{"type":"csv"}},{"name":"d3","url":"data/f3.csv","format":{"type":"csv"}},{"name":"d4","url":"data/f4.csv","format":{"type":"csv"}},{"name":"d5","url":"data/f5.csv","format":{"type":"csv"}},{"name":"d6","url":"data/f6.csv","format":{"type":"csv"}},{"name":"d7","url":"data/f7.csv","format":{"type":"csv"}},{"name":"d8","url":"data/f8.csv","format":{"type":"csv"}},{"name":"d9","url":"data/f9.csv","format":{"type":"csv"}},{"name":"d10","url":"data/f10.csv","format":{"type":"csv"}},{"name":"d11","url":"data/f11.csv","format":{"type":"csv"}},{"name":"d12","url":"data/f12.csv","format":{"type":"csv"}},{"name":"d13","url":"data/f13.csv","format":{"type":"csv"}},{"name":"d14","url":"data/f14.csv","format":{"type":"csv"}},{"name":"d15","url":"data/f15.csv","format":{"type":"csv"}},{"name":"d16","url":"data/f16.csv","format":{"type":"csv"}},{"name":"d17","url":"data/f17.csv","format":{"type":"csv"}}]}
```
