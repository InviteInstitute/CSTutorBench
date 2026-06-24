"""
Performance tracking for evaluate.py and evaluate_all_at_once.py.
Appends one row per run to HumanTools/evaluator_performance.xlsx.
"""

import os

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    _OPENPYXL = True
except ImportError:
    _OPENPYXL = False

XLSX_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "HumanTools", "evaluator_performance.xlsx",
)

HEADERS = [
    "Date", "Judge", "Script", "Response Model", "Trial",
    "Questions", "Calls", "Avg Time/Call (s)", "Avg Tokens/s",
    "Total Input Tokens", "Total Output Tokens", "Total Time (s)",
]

COL_WIDTHS = [18, 28, 16, 28, 7, 10, 7, 18, 14, 18, 18, 14]

C_HDR_BG = "2E4057"
C_HDR_FG = "FFFFFF"
C_ALT_BG = "F7F7F7"


def _init_sheet(ws):
    ws.title = "Performance"
    ws.append(HEADERS)
    hdr_fill = PatternFill("solid", fgColor=C_HDR_BG)
    hdr_font = Font(bold=True, color=C_HDR_FG, size=11)
    for cell in ws[1]:
        cell.fill = hdr_fill
        cell.font = hdr_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for i, w in enumerate(COL_WIDTHS, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    ws.freeze_panes = "A2"


def update_performance(
    judge,
    script,
    response_model,
    trial,
    questions_evaluated,
    calls_made,
    total_input_tokens,
    total_output_tokens,
    total_time_s,
    tps_samples,
):
    """
    Append a performance row to the XLSX.

    tps_samples: list of (eval_count, eval_duration_ns) from each successful call.
    script: "per-criterion" or "all-at-once".
    """
    if not _OPENPYXL:
        print("WARNING: openpyxl not installed — skipping performance log.")
        return
    if calls_made == 0:
        return

    from datetime import datetime

    avg_time = total_time_s / calls_made

    total_gen_tokens = sum(ec for ec, _ in tps_samples)
    total_gen_s = sum(ed / 1e9 for _, ed in tps_samples if ed > 0)
    avg_tps = total_gen_tokens / total_gen_s if total_gen_s > 0 else 0.0

    row = [
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        judge,
        script,
        response_model,
        trial,
        questions_evaluated,
        calls_made,
        round(avg_time, 2),
        round(avg_tps, 1),
        total_input_tokens,
        total_output_tokens,
        round(total_time_s, 1),
    ]

    if os.path.exists(XLSX_PATH):
        wb = openpyxl.load_workbook(XLSX_PATH)
        ws = wb.active
    else:
        wb = openpyxl.Workbook()
        ws = wb.active
        _init_sheet(ws)

    ws.append(row)

    # Alternating row shading
    data_row = ws.max_row
    if data_row % 2 == 0:
        alt_fill = PatternFill("solid", fgColor=C_ALT_BG)
        for cell in ws[data_row]:
            cell.fill = alt_fill

    wb.save(XLSX_PATH)
    print(f"  Performance logged → {XLSX_PATH}")
