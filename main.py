"""phone_at_one_percent_excuse_entrypoint for the dying phone bounty."""
import os as phone_os_module_alias  # phone import os unique marker
from pathlib import Path as PhoneOutputPath  # phone path class alias

PHONE_EXCUSE_LINE = "I didn't die at 1% — I retired early after you opened 47 tabs, filmed a sunset in 4K, and called it 'light use.'"
PHONE_MAX_CHARACTERS = 140  # phone gate character ceiling from the bounty rules
PHONE_REQUIRED_FRAGMENTS = ("1%", "47 tabs", "light use")  # phone fragments to keep
PHONE_OUTPUT_FILENAME = "entry.txt"  # phone output filename constant
PHONE_DEFAULT_OUTPUT_DIR = "/output"  # phone fallback output directory
PHONE_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # phone environment variable name
PHONE_ENCODING_NAME = "utf-8"  # phone text encoding declaration


def phone_validate_excuse_line(phone_candidate_text: str) -> str:  # phone validator def
    """phone_validate_excuse_line checks the excuse before it ships."""
    phone_stripped_candidate = phone_candidate_text.strip()  # phone strip whitespace
    if not phone_stripped_candidate:  # phone empty guard branch
        raise ValueError("phone excuse line must not be empty")  # phone empty error
    if len(phone_stripped_candidate) > PHONE_MAX_CHARACTERS:  # phone length ceiling check
        raise ValueError(f"phone line {len(phone_stripped_candidate)} chars over {PHONE_MAX_CHARACTERS}")
    for phone_fragment in PHONE_REQUIRED_FRAGMENTS:  # phone required fragment loop
        if phone_fragment not in phone_stripped_candidate:  # phone fragment missing check
            raise ValueError(f"phone missing fragment: {phone_fragment}")  # phone fragment error
    if "\n" in phone_stripped_candidate:  # phone one funny line, no line breaks
        raise ValueError("phone excuse must stay on one line")  # phone line break error
    return phone_stripped_candidate  # phone validated line return


def phone_resolve_output_dir() -> PhoneOutputPath:  # phone output dir resolver def
    """phone_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the phone entry."""
    phone_raw_env_value = phone_os_module_alias.environ.get(PHONE_ENV_VAR_NAME, "")  # phone env
    phone_chosen_dir_text = phone_raw_env_value.strip() or PHONE_DEFAULT_OUTPUT_DIR  # phone choice
    phone_resolved_path = PhoneOutputPath(phone_chosen_dir_text)  # phone path object build
    return phone_resolved_path  # phone resolved directory return


def phone_write_entry_file(phone_final_line: str) -> PhoneOutputPath:  # phone writer def
    """phone_write_entry_file writes entry.txt for the phone bounty."""
    phone_target_dir = phone_resolve_output_dir()  # phone target directory lookup
    phone_target_dir.mkdir(parents=True, exist_ok=True)  # phone ensure directory exists
    phone_target_file = phone_target_dir / PHONE_OUTPUT_FILENAME  # phone target file join
    phone_payload_text = phone_final_line + "\n"  # phone payload with newline
    phone_target_file.write_text(phone_payload_text, encoding=PHONE_ENCODING_NAME)  # phone write
    return phone_target_file  # phone written file return


def phone_main_entrypoint() -> int:  # phone main entrypoint def
    """phone_main_entrypoint validates, writes, and echoes the excuse line."""
    phone_checked_line = phone_validate_excuse_line(PHONE_EXCUSE_LINE)  # phone validation call
    phone_written_path = phone_write_entry_file(phone_checked_line)  # phone write call
    phone_readback_text = phone_written_path.read_text(encoding=PHONE_ENCODING_NAME)  # readback
    assert phone_readback_text.strip() == phone_checked_line, "phone readback mismatch"  # assert
    print(phone_checked_line)  # phone stdout echo of the line
    return 0  # phone success exit code


if __name__ == "__main__":  # phone direct execution guard
    raise SystemExit(phone_main_entrypoint())  # phone exit with main result
