def extract_title(markdown: str) -> str:
    items = markdown.split('\n')
    for line in items:
        level = len(line) - len(line.lstrip('#'))
        if level == 1:
            heading = line.lstrip('#')
            if len(heading) == len(heading.strip()):
                continue
            return heading.strip()
    raise Exception('The Title is missing from the markdown!')

def generate_page(from_path, template_path, dest_path: str) -> None:
    pass

print(extract_title('# Hello!'))
print(extract_title('# Hello '))
print(extract_title('## Hello'))
print(extract_title('#winning'))
#print(extract_title(''))
