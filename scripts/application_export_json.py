"""JSON input boundary for the export prototype, without network or data repair."""
import json
import math
from decimal import Decimal, InvalidOperation
from pathlib import Path

try:
    from .validate_applications import load_json, schema_errors as intake_schema_errors
except ImportError:
    from validate_applications import load_json, schema_errors as intake_schema_errors

ROOT = Path(__file__).resolve().parents[1]


def json_value_errors(payload) -> list[str]:
    """Check the documented finite UTF-8 JSON tree using positional diagnostics."""
    errors, active = [], set()

    def visit(value, path, depth):
        kind = type(value)
        if kind not in (dict, list, str, int, float, bool, type(None)):
            errors.append(f'{path}: must contain only JSON values')
            return
        if kind is str:
            try:
                value.encode('utf-8')
            except UnicodeError:
                errors.append(f'{path}: invalid UTF-8 text')
        elif kind is float and not math.isfinite(value):
            errors.append(f'{path}: non-finite numbers are not JSON values')
        elif kind in (dict, list):
            if depth >= 100:
                errors.append(f'{path}: JSON nesting exceeds 100 containers')
                return
            if id(value) in active:
                errors.append(f'{path}: cyclic containers are not JSON values')
                return
            active.add(id(value))
            if kind is dict:
                for index, (key, child) in enumerate(value.items()):
                    if type(key) is not str:
                        errors.append(f'{path}.keys[{index}]: JSON object keys must be strings')
                        continue
                    visit(key, f'{path}.keys[{index}]', depth + 1)
                    visit(child, f'{path}.values[{index}]', depth + 1)
            else:
                for index, child in enumerate(value):
                    visit(child, f'{path}[{index}]', depth + 1)
            active.remove(id(value))

    visit(payload, '$', 0)
    return sorted(set(errors))


def schema_errors(value, schema, path='$') -> list[str]:
    """Keep schema rejection categories without echoing unrecognized input labels."""
    public_fields = set(load_json(ROOT / 'schemas/application.schema.json')['properties'])
    errors = []
    for error in intake_schema_errors(value, schema, path):
        if ': not an allowed value:' in error:
            error = error.split(': not an allowed value:', 1)[0] + ': not an allowed value'
        if ': unknown property ' in error:
            location, name = error.split(': unknown property ', 1)
            error = location + ': unknown property ' + (name if name in public_fields else '<unrecognized>')
        errors.append(error)
    return errors


def load_export_json(path: Path):
    """Reject ambiguous or value-changing decoding within the existing JSON model."""
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('duplicate JSON object key')
            result[key] = value
        return result

    def invalid_constant(_value):
        raise ValueError('non-finite JSON number')

    def exact_float(token):
        value = float(token)
        if not math.isfinite(value):
            raise ValueError('non-finite JSON number')
        try:
            original = Decimal(token)
        except InvalidOperation:
            raise ValueError('JSON number would lose precision') from None
        if Decimal(str(value)) != original:
            raise ValueError('JSON number would lose precision')
        return value

    return json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=unique_pairs,
                      parse_constant=invalid_constant, parse_float=exact_float)
