# Rectangle helpers

Two helpers compute the size of a room.

<!-- COMMENT:t_ae960c52:start -->
```python
def area(width, height):
    return width * height


def volume(width, height, depth):
    return area(width, height) * depth
```
<!-- COMMENT:t_ae960c52:end -->

<!-- COMMENT:t_ae960c52:thread
<comment id="c_a2614068" name="Ada" date="2026-12-10T15:58:28.896Z">
Should this round the result?
</comment>
-->

The result is in square metres.
