# Adds your existing PUBLIC key to the rented machine, so that Claude can log in without a password. Address and key file: tools/machine.sh
# You type the machine's password once, here in the terminal. To undo later: delete that line from ~/.ssh/authorized_keys on the machine.
$cfg = @{}; Get-Content "$PSScriptRoot\machine.sh" | ForEach-Object { if ($_ -match '^(\w+)="(.*)"') { $cfg[$Matches[1]] = $Matches[2] } }
Write-Host "Type the password of the rented machine when asked (nothing is shown while you type)." -ForegroundColor Cyan
Get-Content "$($cfg.KEY).pub" | & "C:\Windows\System32\OpenSSH\ssh.exe" -p $cfg.PORT $cfg.HOST "mkdir -p ~/.ssh; tr -d '\r' >> ~/.ssh/authorized_keys; chmod 700 ~/.ssh; chmod 600 ~/.ssh/authorized_keys; echo KEY ADDED"
