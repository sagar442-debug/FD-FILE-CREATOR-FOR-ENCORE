import json

template_fd = "module.fd"
output_fd = "edited_module.fd"

property_code = "RAM7 VACANTS INSPECTION"

units = [
"UNIT B,	1035 8 ST SE"
]

inspection_items = [
    "No 99 lock on unit",
    "Deadbolt locked, no access",
    "Unit appears occupied, no access",
    "Contractors in unit",
    "Grass requires cutting (June - October, don't report in May)",
    "Snow removal required (November - April, report only 24hrs after snowfall)",
    "Exterior taps, main shut off valve on (November - April)"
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
        "AllowEditPushpinLocation": False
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
        "AllowEditPushpinLocation": False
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
        "AllowEditPushpinLocation": False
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
        "AllowEditPushpinLocation": False
    }


fields = []
field_index = 1

fields.append(create_label(field_index, property_code))
field_index += 1

fields.append(create_textbox(field_index, "Inspector Name?", required=True))
field_index += 1

fields.append(create_datetime(field_index, "Date", "Date", required=True))
field_index += 1

for unit in units:
    unit_trigger_index = field_index

    fields.append(
        create_single_checkmark(
            field_index,
            f"Inspection Details - {unit}",
            required=False
        )
    )
    field_index += 1

    hidden_condition = {
        "Hidden": f"not ([P:1;F:{unit_trigger_index}] eq [1])"
    }

    fields.append(
        create_datetime(
            field_index,
            "Time",
            "Time",
            required=True,
            condition=hidden_condition
        )
    )
    field_index += 1

    fields.append(
        create_multi_option_checkbox(
            field_index,
            "Inspection Details Checklist",
            inspection_items,
            required=False,
            condition=hidden_condition
        )
    )
    field_index += 1

    fields.append(
        create_textbox(
            field_index,
            "Any additional notes for this unit.",
            required=False,
            condition=hidden_condition
        )
    )
    field_index += 1

    fields.append(
        create_label(
            field_index,
            "Photo Notes: Take photo of door, log sheet, washroom and any damage or concerns.",
            condition=hidden_condition
        )
    )
    field_index += 1

    fields.append(
        create_camera(
            field_index,
            "Inspection Photos",
            condition=hidden_condition
        )
    )
    field_index += 1


inner_form = {
    "EngineVersion": 5,
    "LastPageIndex": 1,
    "Pages": [
        {
            "Caption": "Page 1",
            "Index": 1,
            "LastFieldIndex": field_index - 1,
            "Fields": fields,
            "Conditions": {}
        }
    ]
}


with open(template_fd, "r", encoding="utf-8") as f:
    outer_fd = json.load(f)

outer_fd["Form"] = json.dumps(inner_form, separators=(",", ":"))

with open(output_fd, "w", encoding="utf-8") as f:
    json.dump(outer_fd, f, separators=(",", ":"))

print(f"DONE - {output_fd} created successfully")