param(
    [Parameter(Mandatory = $true)][string]$Server,
    [string]$User = "ubuntu",
    [int]$LocalPort = 18080,
    [int]$RemotePanelPort = 8080
)

$arguments = @(
    "-N",
    "-L", "${LocalPort}:127.0.0.1:${RemotePanelPort}",
    "-o", "ServerAliveInterval=30",
    "-o", "ServerAliveCountMax=3",
    "-o", "ExitOnForwardFailure=yes",
    "${User}@${Server}"
)

Write-Host "Panel URL: http://127.0.0.1:$LocalPort"
Write-Host "Keep this window open. Press Ctrl+C to stop the tunnel."
& ssh @arguments
