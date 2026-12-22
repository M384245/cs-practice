# Lab 07 Final Working Version
import csv
import io
import json


def csv_to_records(text):
    if not text.strip():
        return []
    f = io.StringIO(text.strip())
    reader = csv.reader(f)
    try:
        headers = [h.strip() for h in next(reader)]
    except StopIteration:
        return []
    records = []
    for row in reader:
        if not row:
            continue
        row = [r.strip() for r in row]
        record = {headers[i]: (row[i] if i < len(row) else "") for i in range(len(headers))}
        records.append(record)
    return records


def _parse_value(value):
    value = value.strip()
    low = value.lower()

    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False

    # целое число
    try:
        if value.lstrip("+-").isdigit():
            return int(value)
    except Exception:
        pass

    # дробное только с точкой (3,5 останется строкой)
    if "." in value:
        try:
            return float(value)
        except ValueError:
            pass

    return value


def parse_settings(lines):
    result = {}
    current_list = None

    for raw in lines:
        line = raw.split("#", 1)[0].rstrip()
        stripped = line.strip()

        if not stripped:
            continue

        # элемент списка "- значение"
        if stripped.startswith("-"):
            if current_list is not None:
                item = stripped[1:].strip()
                current_list.append(_parse_value(item))
            continue

        # строка "ключ: значение" или "ключ:"
        if ":" in stripped:
            key, value = stripped.split(":", 1)
            key = key.strip()
            value = value.strip()

            if value == "":
                current_list = []
                result[key] = current_list
            else:
                current_list = None
                result[key] = _parse_value(value)

    return result


def merge_by_key(rows, extra, key="id"):
    result = []
    for row in rows:
        k = row.get(key)
        if k in extra:
            # поля самой записи важнее справочника
            merged = dict(extra[k])
            merged.update(row)
            result.append(merged)
        else:
            result.append(dict(row))
    return result


def records_to_json(records):
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)