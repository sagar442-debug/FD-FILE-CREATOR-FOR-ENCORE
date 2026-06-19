import json

template_fd = "module.fd"
output_fd = "new_form.fd"

route_name = "SW VACANT UNITS INSPECTION"
MAX_UNITS_PER_PAGE = 10

properties = {
 'LPK1': ['UNIT 4514,     RICHARDSON RD SW', 'UNIT 4424,     RICHARDSON RD SW'],
 'LPK2': ['UNIT 4550,     RICHARDSON RD SW'],
 'LPK6': ['UNIT 20,     LINCOLN WAY SW'],
 'GBK1': ['UNIT 1,     3805 47 ST SW', 'UNIT 13,     3805 47 ST SW'],
 'GBK4': ['UNIT 51,     GLENGROVE CL SW'],
 'SPH1': ['UNIT 1006,     168 ST MORITZ DR SW',
          'UNIT 1118,     168 ST MORITZ DR SW',
          'UNIT 2104,     168 ST MORITZ DR SW'],
 'STR1': ['UNIT 48,     STRADWICK RI SW',
          'UNIT 206,     36 STRADWICK RI SW',
          'UNIT 601,     36 STRADWICK RI SW',
          'UNIT 605,     36 STRADWICK RI SW',
          'UNIT 805,     58 STRADWICK RI SW'],
 'WLD2': ['UNIT 9,     4012 WORCESTER DR SW'],
 'SPR1': ['UNIT 1506,     907 BARBERRY WK SW',
          'UNIT 1006,     907 BARBERRY WK SW',
          'UNIT 808,     907 BARBERRY WK SW',
          'UNIT 601,     907 BARBERRY WK SW',
          'UNIT 408,     907 BARBERRY WK SW',
          'UNIT 403,     907 BARBERRY WK SW',
          'UNIT 303,     907 BARBERRY WK SW',
          'UNIT 201,     907 BARBERRY WK SW'],
 'RCK1': ['UNIT 206,     1625 42 ST SW',
          'UNIT 106,     1625 42 ST SW',
          'UNIT 103,     1625 42 ST SW',
          'UNIT 1627,     43 ST SW'],
 'KIL2': ['UNIT 2238,     30 ST SW'],
 'SNA1': ['UNIT 102,     1620 12 AVE SW', 'UNIT 105,     1620 12 AVE SW'],
 'BLN2': ['UNIT 204,     1225 14 AVE SW',
          'UNIT 401,     1225 14 AVE SW',
          'UNIT 403,     1225 14 AVE SW',
          'UNIT 503,     1225 14 AVE SW',
          'UNIT 602,     1225 14 AVE SW',
          'UNIT 702,     1225 14 AVE SW'],
 'BLN3': ['UNIT 206,     1121 15 AVE SW',
          'UNIT 207,     1121 15 AVE SW',
          'UNIT 208,     1121 15 AVE SW',
          'UNIT 304,     1121 15 AVE SW',
          'UNIT 402,     1121 15 AVE SW',
          'UNIT 509,     1121 15 AVE SW',
          'UNIT 601,     1121 15 AVE SW'],
 'BNK2': ['UNIT 401,     1451 21 AVE SW', 'UNIT 512,     1451 21 AVE SW'],
 'SOC1': ['UNIT 207,     1733 28 AVE SW', 'UNIT 103,     1733 28 AVE SW'],
 'ENMAX': ['UNIT 1508,     34 AVE SW']
}

inspection_items = [
    "No 99 lock on unit",
    "Deadbolt locked, no access",
    "Unit appears occupied, no access",
    "Contractors in unit",
    "Grass requires cutting (June - October, don't report in May)",
    "Snow removal required (November - April, report only 24hrs after snowfall)",
    "Exterior taps, main shut off valve on (November - April)",
]


def base_field(index, caption, data_type, control_type, condition=None):
    return {
        "Index": index,
        "Caption": caption,
        "DataType": data_type,
        "ControlType": control_type,
        "TextEntryType": "AlphaNumeric",
        "Conditions": condition or {},
        "EnableTextConstraints": False,
        "AllowWhiteSpaces": True,
        "AllowSpecialSymbols": True,
        "MaxTextLength": None,
        "AllowEditPushpinLocation": False,
    }


def create_label(index, caption, condition=None):
    return base_field(index, caption, "Text", "Label", condition)


def create_textbox(index, caption, required=False, condition=None):
    field = base_field(index, caption, "Text", "TextBox", condition)
    if required:
        field["Required"] = True
    return field


def create_datetime(index, caption, format_type, required=True, condition=None):
    field = base_field(index, caption, "DateTime", "DateTime", condition)
    field["DateTimeFormat"] = format_type
    if required:
        field["Required"] = True
    return field


def create_single_checkmark(index, caption, required=False, condition=None):
    field = {
        "Index": index,
        "Caption": caption,
        "Instances": "ArrayType",
        "EntryLimit": -1,
        "DataType": "Int",
        "ControlType": "CheckBox",
        "TextEntryType": "AlphaNumeric",
        "LookupValues": {"1": " "},
        "Conditions": condition or {},
        "LookupKeyOrdering": [1],
        "LastLookupKey": 1,
        "EnableTextConstraints": False,
        "AllowWhiteSpaces": True,
        "AllowSpecialSymbols": True,
        "MaxTextLength": None,
        "AllowEditPushpinLocation": False,
    }
    if required:
        field["Required"] = True
    return field


def create_multi_option_checkbox(index, caption, options, required=False, condition=None):
    lookup_values = {}
    lookup_ordering = []

    for i, option in enumerate(options, start=1):
        lookup_values[str(i)] = option
        lookup_ordering.append(i)

    field = {
        "Index": index,
        "Caption": caption,
        "Instances": "ArrayType",
        "EntryLimit": -1,
        "DataType": "Int",
        "ControlType": "CheckBox",
        "TextEntryType": "AlphaNumeric",
        "LookupValues": lookup_values,
        "Conditions": condition or {},
        "LookupKeyOrdering": lookup_ordering,
        "LastLookupKey": len(options),
        "EnableTextConstraints": False,
        "AllowWhiteSpaces": True,
        "AllowSpecialSymbols": True,
        "MaxTextLength": None,
        "AllowEditPushpinLocation": False,
    }
    if required:
        field["Required"] = True
    return field


def create_camera(index, caption, condition=None):
    return {
        "Index": index,
        "Caption": caption,
        "Instances": "MultiInstancesType",
        "EntryLimit": 10,
        "DataType": "Picture",
        "ControlType": "Camera",
        "Required": True,
        "TextEntryType": "AlphaNumeric",
        "Conditions": condition or {},
        "EnableTextConstraints": False,
        "AllowWhiteSpaces": True,
        "AllowSpecialSymbols": True,
        "MaxTextLength": None,
        "AllowEditPushpinLocation": False,
    }


def chunk_units(units, size):
    for i in range(0, len(units), size):
        yield units[i:i + size]


pages = []

general_fields = []
general_index = 1

general_fields.append(create_label(general_index, route_name))
general_index += 1

general_fields.append(create_textbox(general_index, "Inspector Name?", required=True))
general_index += 1

general_fields.append(create_datetime(general_index, "Date", "Date", required=True))
general_index += 1


pages.append({
    "Caption": "General Info",
    "Index": 1,
    "LastFieldIndex": general_index - 1,
    "Fields": general_fields,
    "Conditions": {},
})


page_index = 2

for property_code, all_units in properties.items():
    unit_chunks = list(chunk_units(all_units, MAX_UNITS_PER_PAGE))

    for part_number, units in enumerate(unit_chunks, start=1):
        fields = []
        field_index = 1

        if len(unit_chunks) > 1:
            page_caption = f"{property_code} - PART {part_number}"
            page_header = f"{property_code} - PART {part_number}"
        else:
            page_caption = property_code
            page_header = property_code

        fields.append(create_label(field_index, page_header))
        field_index += 1

        for unit in units:
            unit_trigger_index = field_index

            fields.append(
                create_single_checkmark(
                    field_index,
                    f"Inspection Details - {unit}",
                    required=False,
                )
            )
            field_index += 1

            hidden_condition = {
                "Hidden": f"not ([P:{page_index};F:{unit_trigger_index}] eq [1])"
            }

            fields.append(
                create_datetime(
                    field_index,
                    "Time",
                    "Time",
                    required=True,
                    condition=hidden_condition,
                )
            )
            field_index += 1

            fields.append(
                create_multi_option_checkbox(
                    field_index,
                    "Inspection Details Checklist",
                    inspection_items,
                    required=False,
                    condition=hidden_condition,
                )
            )
            field_index += 1

            fields.append(
                create_textbox(
                    field_index,
                    "Any additional notes for this unit.",
                    required=False,
                    condition=hidden_condition,
                )
            )
            field_index += 1

            fields.append(
                create_label(
                    field_index,
                    "Photo Notes: Take photo of door, log sheet, washroom and any damage or concerns.",
                    condition=hidden_condition,
                )
            )
            field_index += 1

            fields.append(
                create_camera(
                    field_index,
                    "Inspection Photos",
                    condition=hidden_condition,
                )
            )
            field_index += 1

        pages.append({
            "Caption": page_caption,
            "Index": page_index,
            "LastFieldIndex": field_index - 1,
            "Fields": fields,
            "Conditions": {},
        })

        page_index += 1


inner_form = {
    "EngineVersion": 5,
    "LastPageIndex": page_index - 1,
    "Pages": pages,
}


with open(template_fd, "r", encoding="utf-8") as f:
    outer_fd = json.load(f)

outer_fd["Form"] = json.dumps(inner_form, separators=(",", ":"))

with open(output_fd, "w", encoding="utf-8") as f:
    json.dump(outer_fd, f, separators=(",", ":"))

print(f"DONE - {output_fd} created successfully")
