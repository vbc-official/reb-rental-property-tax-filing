#!/usr/bin/env python3
"""Python runner and input validator for reb-rental-property-tax-filing."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "328",
  "slug": "reb-rental-property-tax-filing",
  "title": "Tính và kê khai thuế cho thuê nhà, văn phòng, mặt bằng (GTGT + TNCN)",
  "description": "Hướng dẫn tính toán chính xác nghĩa vụ thuế GTGT, thuế TNCN, lệ phí môn bài và quy trình kê khai, nộp thuế đối với cá nhân và hộ gia đình cho thuê nhà ở, văn phòng, mặt bằng kinh doanh theo quy định thuế hiện hành.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hợp đồng thuê và doanh thu năm dương lịch",
      "detail": "Giá thuê hàng tháng, kỳ hạn thanh toán, tiền đặt cọc (nếu có bù trừ tiền thuê), thời gian bắt đầu và kết thúc thuê trong năm."
    },
    {
      "field": "Thỏa thuận bên chịu thuế",
      "detail": "Xác định giá thuê đã bao gồm thuế (Gross) hay chưa bao gồm thuế (Net), và bên nào trực tiếp kê khai nộp thuế."
    },
    {
      "field": "Tổng doanh thu cho thuê tại tất cả địa điểm",
      "detail": "Tổng tiền thuê từ các hợp đồng cho thuê tài sản khác nhau của cùng một cá nhân trong năm dương lịch."
    },
    {
      "field": "Hồ sơ pháp lý bên cho thuê và bên thuê",
      "detail": "Mã số thuế cá nhân, CCCD của chủ nhà; mã số thuế doanh nghiệp (nếu bên thuê là tổ chức khai thay)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định ngưỡng doanh thu chịu thuế trong năm dương lịch",
      "actions": [
        "Cộng tổng doanh thu cho thuê phát sinh trong năm dương lịch (từ 01/01 đến 31/12) của cá nhân tại tất cả các hợp đồng thuê tài sản.",
        "Kiểm tra ngưỡng miễn thuế 100 triệu đồng/năm theo Thông tư 100/2021/TT-BTC (lưu ý tính theo doanh thu trọn 12 tháng hay theo từng tháng thực tế phát sinh theo hướng dẫn hiện hành)."
      ]
    },
    {
      "stepTitle": "Quy đổi doanh thu tính thuế (nếu giá thuê chưa bao gồm thuế)",
      "actions": [
        "Nếu hợp đồng ghi giá Net (bên thuê trả thay thuế cho chủ nhà), thực hiện quy đổi doanh thu chưa thuế sang doanh thu đã có thuế để làm căn cứ tính đúng thuế GTGT và TNCN.",
        "Tách riêng các khoản thu hộ, chi hộ điện nước đúng hóa đơn thực tế (nếu có) khỏi doanh thu tính thuế cho thuê."
      ]
    },
    {
      "stepTitle": "Tính số thuế GTGT, thuế TNCN và Lệ phí môn bài phải nộp",
      "actions": [
        "Áp dụng tỷ lệ thuế suất cho hoạt động cho thuê tài sản: 5% thuế GTGT và 5% thuế TNCN trên doanh thu tính thuế.",
        "Xác định mức Lệ phí môn bài theo bậc doanh thu năm (trên 100 đến 300 triệu: 300.000đ; trên 300 đến 500 triệu: 500.000đ; trên 500 triệu: 1.000.000đ)."
      ]
    },
    {
      "stepTitle": "Lập tờ khai 01/TTS và nộp hồ sơ qua cổng Thuế điện tử",
      "actions": [
        "Chọn hình thức kê khai theo từng lần phát sinh kỳ thanh toán hoặc khai một lần theo năm dương lịch.",
        "Đính kèm Phụ lục 01-1/BK-TTS, bản sao hợp đồng thuê (nộp lần đầu hoặc khi có phụ lục điều chỉnh) và nộp qua thuedientu.gdt.gov.vn hoặc Chi cục Thuế nơi có tài sản."
      ]
    },
    {
      "stepTitle": "Lưu trữ chứng từ nộp thuế để hạch toán chi phí doanh nghiệp",
      "actions": [
        "Đối với bên thuê là doanh nghiệp: lưu giữ Hợp đồng thuê, chứng từ thanh toán tiền thuê và giấy nộp tiền thuế vào NSNN (hoặc biên lai thuế) để hạch toán chi phí được trừ TNDN.",
        "Theo dõi hạn nộp tờ khai và tiền thuế chậm nhất là ngày thứ 10 kể từ ngày bắt đầu thời hạn cho thuê của kỳ thanh toán (nếu khai theo kỳ) hoặc ngày cuối cùng của tháng đầu tiên năm tiếp theo (nếu khai theo năm)."
      ]
    }
  ],
  "rules": [
    "Thuế GTGT phải nộp = Doanh thu tính thuế GTGT x 5%; Thuế TNCN phải nộp = Doanh thu tính thuế TNCN x 5%.",
    "Công thức quy đổi giá Net sang giá Gross (tính thuế trên doanh thu đã có thuế): Doanh thu tính thuế = Giá thuê Net / (1 - 0,10) = Giá thuê Net / 0,9.",
    "Cá nhân cho thuê tài sản có tổng doanh thu trong năm dương lịch từ 100 triệu đồng trở xuống không phải nộp thuế GTGT, thuế TNCN và Lệ phí môn bài."
  ],
  "pitfalls": [
    "Tính sai thuế theo công thức lấy trực tiếp 10% nhân với giá Net thay vì quy đổi sang giá Gross (chia cho 0,9), dẫn đến bị truy thu phần thiếu và tiền chậm nộp.",
    "Cá nhân có nhiều nhà cho thuê ở các quận/tỉnh khác nhau, mỗi nơi dưới 100 triệu/năm nhưng tổng cộng trên 100 triệu/năm vẫn thuộc diện phải nộp thuế.",
    "Doanh nghiệp thuê nhà trả tiền mặt trên 20 triệu đồng hoặc thiếu chứng từ nộp thuế thay khi hợp đồng thỏa thuận bên thuê chịu thuế, dẫn đến bị loại chi phí được trừ khi quyết toán thuế TNDN."
  ],
  "checklist": [
    "Bảng tính chi tiết thuế GTGT, TNCN và Lệ phí môn bài theo từng kỳ thanh toán.",
    "Bộ hồ sơ kê khai thuế mẫu 01/TTS và Phụ lục 01-1/BK-TTS.",
    "Lịch nhắc hạn kê khai và nộp thuế theo kỳ thanh toán hoặc theo năm.",
    "Checklist chứng từ hợp lệ cho doanh nghiệp đi thuê để hạch toán chi phí được trừ."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
