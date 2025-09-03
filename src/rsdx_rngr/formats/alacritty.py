# src/rsdx_rngr/formats/alacritty.py
# logic for formatting a palette into the Alacritty TOML format

from jinja2 import Environment, FileSystemLoader


def format(variant_name, palette):
    """
    renders the Alacritty template with the provided palette data

    args:
        variant_name (str): The name of the theme variant (e.g., "rpls")
        palette (dict): The generated color palette for the variant

    returns:
        str: The formatted string content for the .toml file
    """
    # run from root so Jinja2 can find 'templates/' dir
    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("alacritty.toml.j2")

    return template.render(variant_name=variant_name, palette=palette)
