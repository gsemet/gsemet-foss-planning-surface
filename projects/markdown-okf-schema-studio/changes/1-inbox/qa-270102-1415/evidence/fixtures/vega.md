# Vega

## Full spec with signal, expression and tooltip

```vega
{"width":300,"height":120,"padding":5,
"signals":[{"name":"size","value":40,"bind":{"input":"range","min":10,"max":90}}],
"data":[{"name":"t","values":[{"c":"A","v":28},{"c":"B","v":55}],"transform":[{"type":"formula","expr":"datum.v * 2","as":"d"}]}],
"scales":[{"name":"x","type":"band","domain":{"data":"t","field":"c"},"range":"width"},{"name":"y","domain":{"data":"t","field":"d"},"range":"height"}],
"axes":[{"orient":"bottom","scale":"x","title":"category"},{"orient":"left","scale":"y"}],
"marks":[{"type":"rect","from":{"data":"t"},"encode":{"update":{"x":{"scale":"x","field":"c"},"width":{"scale":"x","band":1},"y":{"scale":"y","field":"d"},"y2":{"scale":"y","value":0},"tooltip":{"signal":"datum"}}}},
{"type":"text","encode":{"update":{"x":{"value":10},"y":{"value":10},"text":{"value":"page colour text"}}}},
{"type":"text","encode":{"update":{"x":{"value":10},"y":{"value":30},"text":{"value":"a link"},"href":{"value":"https://example.com"}}}},
{"type":"image","encode":{"update":{"x":{"value":200},"y":{"value":0},"width":{"value":20},"height":{"value":20},"url":{"value":"../pic.png"}}}}]}
```

## Directive with body

```{vega}
:caption: A directive body in YAML

width: 200
height: 80
marks:
  - type: symbol
    encode: {enter: {x: {value: 50}, y: {value: 40}, size: {value: 400}}}
```

## Own config

```vega
{"width":200,"height":80,"config":{"axis":{"labelFontSize":22}},
"scales":[{"name":"x","type":"linear","domain":[0,10],"range":"width"}],"axes":[{"orient":"bottom","scale":"x"}]}
```

## Bad JSON

```vega
{"width": 200,
```

## Vega error

```vega
{"width":200,"height":80,"marks":[{"type":"nosuchmark"}]}
```

## eval attempt

```vega
{"width":200,"height":80,"signals":[{"name":"s","update":"window.alert(1)"}],"marks":[]}
```
