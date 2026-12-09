# Widen a linked or multi-image paragraph in Auto width

Source: intake/request.md (Foreman ask A-31, found by CR-511). In width mode Auto, a linked image alone in a top-level paragraph is not widened, and a top-level paragraph with no text and several images is measured once from its first image, so a wide image after a narrow one does not widen it. Fix the code per SwRS-MDOKFSTUDIO-LAYOUT-023.
