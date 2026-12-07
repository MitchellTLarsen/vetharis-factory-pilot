def slugify(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    parts: list[str] = []
    need_sep = False
    for ch in text:
        if "A" <= ch <= "Z" or "a" <= ch <= "z" or "0" <= ch <= "9":
            if need_sep:
                parts.append("-")
                need_sep = False
            parts.append(ch.lower())
        else:
            need_sep = len(parts) > 0

    slug = "".join(parts)
    if len(slug) > 64:
        slug = slug[:64].rstrip("-")
    return slug