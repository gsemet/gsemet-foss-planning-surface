# Rectangle helpers

Two helpers compute the size of a room.

<!-- COMMENT:t_3c5502d6:start -->
```python
# size of a room
import math

def area(width, height):
    return width * height


def volume(width, height, depth):
    return area(width, height) * depth
```
<!-- COMMENT:t_3c5502d6:end -->

<!-- COMMENT:t_3c5502d6:thread
<target kind="code" block="1" start="2:12" end="2:25">
width * height
</target>
<comment id="c_74db7832" name="Ada" date="2026-12-10T15:54:29.710Z">
Should this round the result?
</comment>
-->

The result is in square metres.
