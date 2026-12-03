"""Assembly library test.

1. every program passes asm_lint (labels resolve, operands balance, it exits)
2. every program carries the four header lines
3. every program's own keywords route back to that program
4. answer.py writes the .asm file for a sample of requests, byte for byte
5. a plain C++ keyword is still answered with C++, not assembly
"""

import os
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(BASE, "DSA_Kit")
sys.path.insert(0, PKG)

import asm_catalog  # noqa: E402
import asm_lint  # noqa: E402
import dos_run  # noqa: E402

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), str(detail)[:200]))
    print("[%s] %-58s %s" % ("PASS" if ok else "FAIL", name, str(detail)[:70]))
    return ok


def run(args, stdin=None, env=None):
    return subprocess.run(args, cwd=PKG, input=stdin, capture_output=True, text=True,
                          env=env, timeout=180)



EXPECT = {
    "001_video_hello_world.asm": "hello world",
    "003_video_colour_each_letter.asm": "colourful",
    "004_video_vowels_highlight.asm": "computer architecture",
    "005_video_reverse_string.asm": "ylbmessa",
    "008_video_rectangle_border.asm": "------",
    "013_video_number_single_digit.asm": "50",
    "014_video_multidigit_number.asm": "47",
    "015_video_hex_display.asm": "beef",
    "016_video_binary_display.asm": "10100101",
    "017_video_number_triangle.asm": "12131415161718192021",
    "018_video_ascii_table.asm": "abcdef",
    "019_bios_print_string.asm": "printed with int 10h",
    "020_bios_set_mode_clear.asm": "clean screen!",
    "022_bios_get_cursor.asm": "row = 9",
    "023_bios_write_char_attribute.asm": "**********",
    "024_bios_teletype.asm": "tele type output",
    "030_bios_scroll_window.asm": "line three",
    "031_bios_print_string_attr.asm": "coloured with one interrupt",
    "032_bios_rainbow_text.asm": "rainbow",
    "033_bios_hello_int10.asm": "hello world (bios)",
    "034_bios_write_at_cursor.asm": "#####",
    "037_keyboard_arrow_keys.asm": "not an arrow",
    "039_keyboard_count_keys.asm": "keys pressed:",
    "043_keyboard_uppercase.asm": "ab",
    "044_keyboard_scancode.asm": "1e",
    "045_dos_print_string.asm": "printed with int 21h",
    "046_dos_print_char.asm": "abc",
    "048_dos_print_roll_number.asm": "25f0537",
    "049_dos_print_date.asm": "30/11/2026",
    "051_string_length_scasb.asm": "length = 17",
    "052_string_copy_movsb.asm": "copy this text",
    "053_string_compare_cmpsb.asm": "strings are equal",
    "054_string_concatenate.asm": "assembly language",
    "055_string_find_char.asm": "position (0 based) = 3",
    "056_string_count_vowels.asm": "vowels = 15",
    "057_string_to_upper.asm": "assembly language",
    "058_string_to_lower.asm": "assembly language",
    "059_string_palindrome.asm": "it is a palindrome",
    "060_string_replace_char.asm": "cxnxdx xustrxlix",
    "061_string_count_words.asm": "words = 5",
    "063_string_reverse_in_place.asm": "em esrever",
    "064_string_char_frequency.asm": "count = 4",
    "066_string_compare_ignore_case.asm": "same word",
    "067_numbers_add.asm": "sum = 5555",
    "068_numbers_multiply.asm": "product = 132",
    "070_numbers_factorial.asm": "factorial = 720",
    "071_numbers_fibonacci.asm": "8 13 21 34",
    "072_numbers_prime.asm": "prime",
    "073_array_sum.asm": "sum = 175",
    "074_array_max.asm": "maximum = 88",
    "075_array_min.asm": "minimum = 3",
    "076_array_average.asm": "average = 30",
    "077_sort_bubble.asm": "3 7 10 25 42 88",
    "078_sort_selection.asm": "11 12 22 25 64",
    "079_search_linear.asm": "found at index 3",
    "080_search_binary.asm": "found at index 4",
    "081_array_even_odd.asm": "even = 3",
    "082_numbers_reverse_digits.asm": "reversed = 54321",
    "083_stack_push_pop.asm": "133 222 311",
    "084_stack_reverse_array.asm": "5 4 3 2 1",
    "085_subroutine_max.asm": "larger = 88",
    "086_subroutine_print_array.asm": "10 20 30 40 50",
    "087_recursive_factorial.asm": "factorial = 720",
    "088_recursive_fibonacci.asm": "fibonacci = 55",
    "089_subroutine_registers.asm": "difference = 18",
    "090_subroutine_stack_params.asm": "total = 350",
    "091_subroutine_local_vars.asm": "square = 144",
    "092_stack_balanced_parentheses.asm": "balanced",
    "093_hook_keyboard_isr.asm": "key presses counted",
    "094_timer_interrupt_1c.asm": "waiting about one second",
    "095_custom_interrupt_80h.asm": "int 80h handler was called",
    "096_ivt_read.asm": "int 21h vector",
    "097_int3_breakpoint.asm": "after the breakpoint",
    "098_hardware_keyboard_flags.asm": "keyboard flag byte",
    "101_bit_swap_pairs.asm": "swapped = 0078",
    "102_bit_trace_flags.asm": "0703",
    "103_bit_swap_nibbles.asm": "ax = 2143",
    "104_bit_count_complement.asm": "ones = 4  ax = 00f0",
    "105_bit_multiply_32x32.asm": "0000:0000:0626:0060",
    "106_bit_extract_byte.asm": "byte = 0099",
    "107_bit_complement_one.asm": "bx = 0040",
    "108_bit_ones_until_one.asm": "iterations = 2  ax = 1",
    "109_bit_and_or_xor_not.asm": "0003 003f 003c fff0",
    "110_bit_test_positions.asm": "bits = 10100101",
    "111_bit_count_shift.asm": "ones = 6",
    "112_bit_count_rotate.asm": "ones = 6",
    "113_bit_reverse_byte.asm": "reversed = 002d",
    "114_bit_swap_nibbles_byte.asm": "swapped = 00c3",
    "115_bit_swap_bytes_word.asm": "swapped = 3412",
    "116_bit_multiply_ten.asm": "37 x 10 = 370",
    "117_bit_divide_eight.asm": "200 / 8 = 25",
    "118_bit_signed_shift.asm": "shr = 0fff  sar = ffff",
    "119_bit_rotate_left_right.asm": "rol 3 = 000c  ror 2 = 0003",
    "120_bit_rotate_through_carry.asm": "ax = 0001",
    "121_bit_add_32.asm": "sum = 1235:5677",
    "122_bit_sub_32.asm": "difference = 1233:5679",
    "123_bit_shift_32_left.asm": "shifted = 0003:0000",
    "124_bit_shift_32_right.asm": "shifted = 0001:8000",
    "125_bit_multiply_shift_add.asm": "13 x 11 = 143",
    "126_bit_multiply_3_5_9.asm": "63 105 189",
    "127_bit_parity.asm": "even parity",
    "128_bit_even_odd.asm": "even",
    "129_bit_pack_nibbles.asm": "packed = 00a5",
    "130_bit_unpack_nibbles.asm": "high = a  low = 5",
    "131_bit_bcd_to_binary.asm": "binary = 27",
    "132_bit_binary_to_bcd.asm": "packed bcd = 0027",
    "133_bit_shift_by_cl.asm": "1 2 4 8 16",
    "134_bit_count_array.asm": "total one bits = 12",
    "100_final_banner.asm": "assembly language template",
}


def find_nasm():
    return os.environ.get("NASM") or shutil.which("nasm")

def main():
    programs = asm_catalog.load()
    print("ASM TEST - %d programs" % len(programs))
    print("=" * 76)
    check("134 programs present", len(programs) == 134, len(programs))

    bad = [(entry["file"], asm_lint.check_file(os.path.join(PKG, "asm", entry["file"])))
           for entry in programs]
    bad = [(name, problems) for name, problems in bad if problems]
    check("every program passes asm_lint", not bad, bad[:2])

    missing = []
    for entry in programs:
        lines = entry["text"].splitlines()
        head = "\n".join(lines[:4])
        for tag in ("; KEYWORDS:", "; Task", "; Build", "; Run"):
            if tag not in head:
                missing.append((entry["file"], tag))
    check("every program has the 4 header lines", not missing, missing[:3])

    routed = 0
    wrong = []
    for entry in programs:
        phrase = entry["title"]
        hit = asm_catalog.detect(phrase)
        if hit and hit["file"] == entry["file"]:
            routed += 1
        else:
            wrong.append((entry["file"], phrase, hit["file"] if hit else "none"))
    check("every title routes to its own program", routed == len(programs),
          "%d/%d %s" % (routed, len(programs), wrong[:2]))

    scratch = tempfile.mkdtemp(prefix="asm_out_")
    env = dict(os.environ)
    env["KIT_OUT_DIR"] = scratch
    env.pop("PYTHONPATH", None)

    sample = ["display memory hello world", "print string using interrupts",
              "create a rectangle", "display a hexadecimal number",
              "asm count vowels", "asm bubble sort array", "asm factorial recursive",
              "asm hook keyboard interrupt", "asm read the ivt",
              "asm clear the screen"]
    good = 0
    for request in sample:
        for name in os.listdir(scratch):
            if name != "_LAST.txt":
                os.remove(os.path.join(scratch, name))
        done = run([sys.executable, "answer.py"], stdin=request + "\nEND\n", env=env)
        files = [n for n in os.listdir(scratch) if n.endswith(".asm")]
        if done.returncode != 0 or len(files) != 1:
            print("   %-34s -> %s" % (request, files or "no .asm file"))
            continue
        text = open(os.path.join(scratch, files[0]), encoding="utf-8").read()
        hit = asm_catalog.detect(request)
        if hit and text == hit["text"] and not asm_lint.check_file(os.path.join(scratch, files[0])):
            good += 1
        else:
            print("   %-34s -> wrong file" % request)
        if any(n.startswith("notes_") for n in os.listdir(scratch)):
            print("   %-34s -> wrote a notes file" % request)
            good -= 1
    check("answer.py writes the .asm file, no notes", good == len(sample),
          "%d/%d" % (good, len(sample)))

    for name in os.listdir(scratch):
        if name != "_LAST.txt":
            os.remove(os.path.join(scratch, name))
    run([sys.executable, "answer.py"], stdin="heap\nEND\n", env=env)
    cpp = [n for n in os.listdir(scratch) if n.endswith(".cpp")]
    asm = [n for n in os.listdir(scratch) if n.endswith(".asm")]
    check("a C++ keyword stays C++", len(cpp) == 2 and not asm, (cpp, asm))

    nasm = find_nasm()
    if not nasm:
        print("[SKIP] nasm not found - assembly and running checks need it")
    else:
        os.environ["NASM"] = nasm
        bad = []
        for entry in programs:
            source = os.path.join(PKG, "asm", entry["file"])
            image = dos_run.assemble(source)
            if not image:
                bad.append(entry["file"])
        check("every program assembles with nasm", not bad, bad[:3])

        statuses = {}
        outputs = {}
        for entry in programs:
            machine = dos_run.run_program(os.path.join(PKG, "asm", entry["file"]))
            statuses[entry["file"]] = machine.status
            outputs[entry["file"]] = machine
        wrong = {name: status for name, status in statuses.items()
                 if status not in ("exit", "waiting for a key")}
        check("every program runs to the end", not wrong, wrong)

        missed = []
        for name, wanted in EXPECT.items():
            machine = outputs.get(name)
            if machine is None:
                missed.append((name, "not run"))
                continue
            seen = (machine.output() + " " + machine.screen_text()).lower()
            if wanted not in seen:
                missed.append((name, wanted))
        check("the expected text appears on screen", not missed, missed[:3])

        diagonal = outputs["006_video_diagonal_text.asm"]
        painted = [row for row in diagonal.screen_text().splitlines() if row.strip()]
        check("diagonal text puts one letter on each row", len(painted) == 8,
              len(painted))

        graphics = ["026_bios_pixel_mode13.asm", "027_bios_line_mode13.asm",
                    "028_bios_rectangle_mode13.asm", "029_bios_colour_palette.asm"]
        empty = [name for name in graphics if not outputs[name].pixels]
        check("graphics programs draw pixels", not empty, empty)

        coloured = []
        for name in ("009_video_filled_rectangle.asm", "010_video_checkerboard.asm",
                     "011_video_colour_bar.asm"):
            machine = outputs[name]
            tints = {attr for row in machine.attrs() for attr in row}
            if len(tints) < 2:
                coloured.append((name, tints))
        check("colour programs use more than one attribute", not coloured, coloured)

    failed = [r for r in results if not r[1]]
    print("=" * 76)
    if failed:
        print("ASM TEST FAILED - %d of %d checks" % (len(failed), len(results)))
        for name, _ok, detail in failed:
            print("   " + name, detail)
        return 1
    shutil.rmtree(scratch, ignore_errors=True)
    print("ASM TEST PASSED - %d / %d checks" % (len(results), len(results)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
