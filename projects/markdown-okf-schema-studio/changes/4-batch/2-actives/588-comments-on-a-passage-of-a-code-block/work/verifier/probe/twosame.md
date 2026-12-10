# Rectangle helpers

Two helpers compute the size of a room.

<!-- COMMENT:t_ae960c52:start -->
<!-- COMMENT:t_a2f03445:start -->
```python
def area(width, height):
    return width * height


def volume(width, height, depth):
    return area(width, height) * depth
```
<!-- COMMENT:t_a2f03445:end -->
<!-- COMMENT:t_ae960c52:end -->

<!-- COMMENT:t_ae960c52:thread
<target kind="code" block="1" start="2:12" end="2:25">
width * height
</target>
<comment id="c_a2614068" name="Ada" date="2026-12-10T15:58:28.896Z">
Should this round the result?
</comment>
-->

<!-- COMMENT:t_a2f03445:thread
<target kind="code" block="1" start="2:12" end="2:25">
width * height
</target>
<comment id="c_677c554a" name="Ada" date="2026-12-10T16:10:12.727Z">
second
</comment>
-->

The result is in square metres.
