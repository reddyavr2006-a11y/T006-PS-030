def calculate_employer_excess_tax(
        basic_salary,
        employer_contribution):

    taxable_limit = (
        basic_salary * 0.10
    )

    if employer_contribution <= taxable_limit:

        return {
            "taxable_amount": 0,
            "status": "No Tax"
        }

    excess = (
        employer_contribution -
        taxable_limit
    )

    return {
        "taxable_amount": excess,
        "status": "Taxable"
    }


def generate_tax_lines(
        commands,
        subscribers):

    tax_lines = []

    salary_lookup = {}

    for subscriber in subscribers:

        salary_lookup[
            subscriber["subscriber_id"]
        ] = float(
            subscriber[
                "basic_salary_monthly"
            ]
        )

    for command in commands:

        parts = command.split("|")

        if parts[0] != "CONTRIBUTE":
            continue

        subscriber_id = parts[2]

        contribution_type = parts[5]

        contribution_amount = float(
            parts[6]
        )

        if contribution_type != "EMPLOYER":
            continue

        if subscriber_id not in salary_lookup:
            continue

        basic_salary = salary_lookup[
            subscriber_id
        ]

        result = (
            calculate_employer_excess_tax(
                basic_salary,
                contribution_amount
            )
        )

        if (
            result["taxable_amount"]
            <= 0
        ):
            continue

        tax_lines.append([

            subscriber_id,

            "CURRENT_FY",

            "EMPLOYER_EXCESS",

            result[
                "taxable_amount"
            ],

            "AS_PER_SLAB",

            result[
                "taxable_amount"
            ]
        ])

    return tax_lines