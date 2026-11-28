# Chép skill dùng chung sang Antigravity (Antigravity không đi theo junction; Claude và Codex dùng junction nên tự cập nhật).
# Chạy lại sau mỗi lần sửa skill trong shared-skills.
$src = Join-Path $PSScriptRoot "hoang-dung-bds-video-doc"
foreach ($d in @("$HOME\.gemini\config\skills", "$HOME\.gemini\antigravity\skills")) {
  $t = Join-Path $d "hoang-dung-bds-video-doc"
  if ((Test-Path $t) -and (Get-Item $t).LinkType) { cmd /c rmdir "$t" }  # chỉ gỡ liên kết, không xoá bản gốc
  robocopy $src $t /MIR /NJH /NJS /NFL /NDL | Out-Null
  "$t : SKILL.md = $(Test-Path (Join-Path $t 'SKILL.md'))"
}
