<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-rental-property-tax-filing.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-rental-property-tax-filing'
)

$ErrorActionPreference = 'Stop'
$SkillId = '328'
$SkillSlug = 'reb-rental-property-tax-filing'
$RepoUrl = 'https://github.com/vbc-official/reb-rental-property-tax-filing.git'

$RequiredInputs = @(
    @{ Field = 'Hợp đồng thuê và doanh thu năm dương lịch'; Detail = 'Giá thuê hàng tháng, kỳ hạn thanh toán, tiền đặt cọc (nếu có bù trừ tiền thuê), thời gian bắt đầu và kết thúc thuê trong năm.' },
    @{ Field = 'Thỏa thuận bên chịu thuế'; Detail = 'Xác định giá thuê đã bao gồm thuế (Gross) hay chưa bao gồm thuế (Net), và bên nào trực tiếp kê khai nộp thuế.' },
    @{ Field = 'Tổng doanh thu cho thuê tại tất cả địa điểm'; Detail = 'Tổng tiền thuê từ các hợp đồng cho thuê tài sản khác nhau của cùng một cá nhân trong năm dương lịch.' },
    @{ Field = 'Hồ sơ pháp lý bên cho thuê và bên thuê'; Detail = 'Mã số thuế cá nhân, CCCD của chủ nhà; mã số thuế doanh nghiệp (nếu bên thuê là tổ chức khai thay).' }
)
$Checklist = @(
    'Bảng tính chi tiết thuế GTGT, TNCN và Lệ phí môn bài theo từng kỳ thanh toán.',
    'Bộ hồ sơ kê khai thuế mẫu 01/TTS và Phụ lục 01-1/BK-TTS.',
    'Lịch nhắc hạn kê khai và nộp thuế theo kỳ thanh toán hoặc theo năm.',
    'Checklist chứng từ hợp lệ cho doanh nghiệp đi thuê để hạch toán chi phí được trừ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tính và kê khai thuế cho thuê nhà, văn phòng, mặt bằng (GTGT + TNCN)'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
