"""One registry for creator evidence and production shot requirements."""
FORMATS = {
    "testimonial": ("release", "buyer", "product"),
    "demo": ("feature", "operation", "result"),
    "listicle": ("detail1", "detail2", "detail3"),
    "montage": ("room", "product", "detail1", "room2"),
    "split": ("before", "after"),
    "behind": ("crew", "setup", "room2"),
    "tutorial": ("measure", "mark", "check"),
    "unboxing": ("sealed", "opening", "contents"),
}


def plans():
    for name, keys in FORMATS.items():
        yield name, [k for k in keys if k != "release"]
