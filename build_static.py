from pathlib import Path

from app import app


ROOT = Path(__file__).resolve().parent
PAGES = {
    "/": "index.html",
    "/servicos": "servicos/index.html",
    "/sobre-nos": "sobre-nos/index.html",
    "/contato": "contato/index.html",
}


def build_static_site():
    with app.test_client() as client:
        for route, output_name in PAGES.items():
            response = client.get(route)
            if response.status_code >= 400:
                raise RuntimeError(f"Failed to render {route}: HTTP {response.status_code}")

            output_path = ROOT / output_name
            relative_root = "../" * len(output_path.parent.relative_to(ROOT).parts)
            site_root = relative_root or "./"
            html = response.get_data(as_text=True)
            html = html.replace('href="/"', f'href="{site_root}"')
            html = html.replace('href="/servicos"', f'href="{relative_root}servicos/"')
            html = html.replace('href="/sobre-nos"', f'href="{relative_root}sobre-nos/"')
            html = html.replace('href="/contato"', f'href="{relative_root}contato/"')
            html = html.replace('"/static/', f'"{relative_root}static/')
            html = "\n".join(line.rstrip() for line in html.splitlines()) + "\n"

            if "{{" in html or "{%" in html or 'href="/' in html or 'src="/' in html:
                raise ValueError(f"Template was not fully rendered for {route}")

            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(html, encoding="utf-8")
            print(f"Generated {output_path.relative_to(ROOT)}")


if __name__ == "__main__":
    build_static_site()
