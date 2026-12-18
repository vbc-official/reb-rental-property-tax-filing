#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="328"
SKILL_SLUG="reb-rental-property-tax-filing"
REPO_URL="https://github.com/vbc-official/reb-rental-property-tax-filing.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hợp đồng thuê và doanh thu năm dương lịch" "Giá thuê hàng tháng, kỳ hạn thanh toán, tiền đặt cọc (nếu có bù trừ tiền thuê), thời gian bắt đầu và kết thúc thuê trong năm."
  printf '  - %s: %s\n' "Thỏa thuận bên chịu thuế" "Xác định giá thuê đã bao gồm thuế (Gross) hay chưa bao gồm thuế (Net), và bên nào trực tiếp kê khai nộp thuế."
  printf '  - %s: %s\n' "Tổng doanh thu cho thuê tại tất cả địa điểm" "Tổng tiền thuê từ các hợp đồng cho thuê tài sản khác nhau của cùng một cá nhân trong năm dương lịch."
  printf '  - %s: %s\n' "Hồ sơ pháp lý bên cho thuê và bên thuê" "Mã số thuế cá nhân, CCCD của chủ nhà; mã số thuế doanh nghiệp (nếu bên thuê là tổ chức khai thay)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính chi tiết thuế GTGT, TNCN và Lệ phí môn bài theo từng kỳ thanh toán."
  printf '%s\n' "2. [ ] Bộ hồ sơ kê khai thuế mẫu 01/TTS và Phụ lục 01-1/BK-TTS."
  printf '%s\n' "3. [ ] Lịch nhắc hạn kê khai và nộp thuế theo kỳ thanh toán hoặc theo năm."
  printf '%s\n' "4. [ ] Checklist chứng từ hợp lệ cho doanh nghiệp đi thuê để hạch toán chi phí được trừ."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
