from pathlib import Path
import re

terraform_file = Path("../terraform/modules/nsg/main.tf")

content = terraform_file.read_text(encoding="utf-8")

pattern = r'source_address_prefix\s*=\s*"\*"'

match = re.search(pattern, content)

if match:

    print("Vulnerability found.")

    fixed_content = re.sub(
        pattern,
        'source_address_prefix = "10.0.0.0/24"',
        content
    )

    terraform_file.write_text(
        fixed_content,
        encoding="utf-8"
    )

    print("Terraform vulnerability fixed.")

else:

    print("No vulnerability found.")