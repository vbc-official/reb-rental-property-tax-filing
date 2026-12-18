import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
