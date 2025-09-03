# build.py
# main CLI entry point for the rsdx-rngr build system
# orchestrates the rules, generation, and templating

import os
import argparse
from jinja2 import Environment, FileSystemLoader

# project modules installed in editable mode
from rsdx_rngr.core import generation
from rsdx_rngr import rules

# project formatters
from rsdx_rngr.formats import alacritty


def main():
    # map format names to respective formatter modules
    formatters = {
        "alacritty": alacritty,
        # "xresources": xresources,
    }

    parser = argparse.ArgumentParser(description="Generate rsdx-rngr theme files.")
    parser.add_argument(
        "-f",
        "--format",
        choices=formatters.keys(),
        required=True,
        help="The output format to generate.",
    )
    args = parser.parse_args()

    try:
        # 1. generate master palette data from programmatic rules
        macro_palette = generation.generate_macro_palette()

        # 2. select correct formatter given user input
        formatter = formatters[args.format]

        # 3. create output dir
        output_dir = os.path.join("dist", args.format)
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        print(f"🎨 Generating {args.format} themes...")
        for name, config in rules.VARIANTS_CONFIG.items():
            # generate specific 16-color palette for variant
            variant_palette = generation.generate_variant_palette(config, macro_palette)

            # use selected formatter
            rendered_content = formatter.format(name, variant_palette)

            # determine correct file extension
            file_extension = ".toml"  # Default, could be made dynamic
            if args.format == "xresources":
                file_extension = ".Xresources"

            output_path = os.path.join(output_dir, f"rsdx-rngr-{name}{file_extension}")
            with open(output_path, "w") as f:
                f.write(rendered_content)

        print(f"\n✅ Success! All 6 {args.format} themes generated in '{output_dir}/'")

    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
