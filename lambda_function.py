from maze import generate_maze

def lambda_handler(event, context):
    walls = generate_maze(20, 20)
    svg = to_svg(walls, 20, 20)
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "image/svg+xml",
            "Access-Control-Allow-Origin": "*"
        },
        "body": svg
    }



def to_svg(walls, cols, rows, cell=20, stroke=3):
    size_x, size_y = cols * cell, rows * cell
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{size_x}" height="{size_y}">']
    lines.append(f'<rect width="{size_x}" height="{size_y}" fill="#0f1117"/>')
    color = "#4f8ef7"
    s = f'stroke="{color}" stroke-width="{stroke}" stroke-linecap="round"'

    for y in range(rows):
        for x in range(cols):
            n, s_wall, e, w = walls[y][x]
            px, py = x * cell, y * cell
            if n: lines.append(f'<line {s} x1="{px}" y1="{py}" x2="{px+cell}" y2="{py}"/>')
            if s_wall: lines.append(f'<line {s} x1="{px}" y1="{py+cell}" x2="{px+cell}" y2="{py+cell}"/>')
            if e: lines.append(f'<line {s} x1="{px+cell}" y1="{py}" x2="{px+cell}" y2="{py+cell}"/>')
            if w: lines.append(f'<line {s} x1="{px}" y1="{py}" x2="{px}" y2="{py+cell}"/>')

    lines.append('</svg>')
    return '\n'.join(lines)