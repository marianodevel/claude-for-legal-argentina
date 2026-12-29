<#
.SYNOPSIS
Instala globalmente las skills, comandos y agentes de claude-for-legal-argentina
para Antigravity, OpenCode y/o Claude Code en Windows.
#>
param(
    [ValidateSet("antigravity", "opencode", "claude", "all")]
    [string]$Target = "all",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$RepoPosix = $RepoRoot -replace '\\', '/'
Write-Host "Repo raiz: $RepoRoot"
Write-Host "Target: $Target | Dry-run: $DryRun"

function Install-Tree {
    param([string]$SrcDir, [string]$DstDir, [string]$Label)
    if ($DryRun) {
        Write-Host "[dry-run] Instalar ${Label}: $SrcDir -> $DstDir (reescribiendo argentina/ -> $RepoPosix/argentina/)"
        Get-ChildItem -Path $SrcDir -Recurse -File | Sort-Object FullName | ForEach-Object {
            Write-Host ("  - " + $_.FullName.Substring($SrcDir.Length + 1))
        }
        return
    }
    New-Item -ItemType Directory -Force -Path $DstDir | Out-Null
    Get-ChildItem -Path $SrcDir -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($SrcDir.Length + 1)
        $out = Join-Path $DstDir $rel
        New-Item -ItemType Directory -Force -Path (Split-Path $out -Parent) | Out-Null
        if ($_.Extension -eq ".md") {
            $text = [System.IO.File]::ReadAllText($_.FullName, [System.Text.Encoding]::UTF8)
            $text = [System.Text.RegularExpressions.Regex]::Replace($text, '(?<![\w/])argentina/', "$RepoPosix/argentina/")
            [System.IO.File]::WriteAllText($out, $text, (New-Object System.Text.UTF8Encoding($false)))
        } else {
            Copy-Item -Path $_.FullName -Destination $out -Force
        }
    }
    Write-Host "OK: $Label instalado en $DstDir"
}

$UserHome = $env:USERPROFILE
if ($Target -eq "antigravity" -or $Target -eq "all") {
    Install-Tree (Join-Path $RepoRoot ".agents\skills") (Join-Path $UserHome ".gemini\config\skills") "Antigravity skills"
}
if ($Target -eq "opencode" -or $Target -eq "all") {
    Install-Tree (Join-Path $RepoRoot ".agents\skills") (Join-Path $UserHome ".config\opencode\skills") "OpenCode skills"
    Install-Tree (Join-Path $RepoRoot ".opencode\commands") (Join-Path $UserHome ".config\opencode\commands") "OpenCode commands"
    Install-Tree (Join-Path $RepoRoot ".opencode\agents") (Join-Path $UserHome ".config\opencode\agents") "OpenCode agents"
}
if ($Target -eq "claude" -or $Target -eq "all") {
    Install-Tree (Join-Path $RepoRoot ".agents\skills") (Join-Path $UserHome ".claude\skills") "Claude Code skills"
}
Write-Host "Listo. Nota: argentina/legal.local.md no se toca ni se copia."
