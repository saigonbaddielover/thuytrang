#Requires -Version 7.0
[CmdletBinding()]
param(
 [Parameter(Mandatory)][string[]]$Sources,
 [Parameter(Mandatory)][string]$Output,
 [int]$Dpi=150,
 [ValidateSet('Mares','Word')][string]$Renderer='Mares',
 [string]$HostName='mares',
 [string]$RemoteRepo='/home/manhnd/workspace/SGBL/thuytrang',
 [switch]$Force
)
. "$PSScriptRoot/native.ps1"
function Invoke-CheckedProcess([string]$Exe,[string[]]$Arguments,[int]$TimeoutSeconds=180) {
 $info=[Diagnostics.ProcessStartInfo]::new()
 $info.FileName=$Exe;$info.UseShellExecute=$false;$info.CreateNoWindow=$true
 $info.RedirectStandardInput=$true;$info.RedirectStandardOutput=$true;$info.RedirectStandardError=$true
 foreach($arg in $Arguments){$info.ArgumentList.Add($arg)}
 $proc=[Diagnostics.Process]::new();$proc.StartInfo=$info
 try{
  [void]$proc.Start();$proc.StandardInput.Close()
  $stdout=$proc.StandardOutput.ReadToEndAsync();$stderr=$proc.StandardError.ReadToEndAsync()
  if(!$proc.WaitForExit($TimeoutSeconds*1000)){$proc.Kill($true);throw "$Exe timed out: $($Arguments -join ' ')"}
  if(!$stdout.Wait(5000) -or !$stderr.Wait(5000)){throw "$Exe did not close output streams."}
  $outText=$stdout.Result;$errText=$stderr.Result
  if($errText){Write-Verbose $errText}
  if($proc.ExitCode -ne 0){throw "$Exe failed ($($proc.ExitCode)): $errText"}
  $outText.Trim()
 }finally{$proc.Dispose()}
}
$inputs=@($Sources | ForEach-Object {(Resolve-Path -LiteralPath $_).Path})
if(!$inputs.Count -or @($inputs | Sort-Object -Unique).Count -ne $inputs.Count){throw 'Specify a nonempty, unique, ordered source list.'}
if($inputs | Where-Object {[IO.Path]::GetExtension($_) -notin '.docx','.pdf'}){throw 'Only DOCX/PDF sources are supported.'}
$out=[ExamNative]::Output((Resolve-LocalPath $Output),$Force.IsPresent,[string[]]$inputs)
if([IO.Path]::GetExtension($out) -ine '.pdf'){throw 'Expected PDF output.'}
[void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($out))
$stage=Join-Path ([IO.Path]::GetDirectoryName($out)) ('.pdf-qa-'+[guid]::NewGuid().ToString('N')+'.pdf')
try {
 if($Renderer -eq 'Word'){
  if($inputs.Count -ne 1 -or [IO.Path]::GetExtension($inputs[0]) -ine '.docx'){throw 'Word renderer accepts one DOCX. Use Mares for lossless PDF merging.'}
  if(-not [Environment]::UserInteractive -or (Get-Process -Id $PID).SessionId -eq 0){throw 'Word COM requires an interactive desktop. Use Mares over SSH.'}
  if(Get-Process WINWORD -ErrorAction SilentlyContinue){throw 'Close Word before isolated native export, or use Mares.'}
  $word=$null;$doc=$null
  try{
   $word=New-Object -ComObject Word.Application
   $word.Visible=$false;$word.DisplayAlerts=0
   $doc=$word.Documents.Open($inputs[0],$false,$true)
   $doc.ExportAsFixedFormat($stage,17)
  }finally{if($null -ne $doc){$doc.Close(0);[void][Runtime.InteropServices.Marshal]::ReleaseComObject($doc)};if($null -ne $word){$word.Quit();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($word)}}
 }else{
  # Canonical PDF renderer and lossless merger on existing Mares.
  # No install, no change to either repo, no untrusted filenames in remote shell.
  if($HostName -notmatch '^[A-Za-z0-9._-]+$' -or $RemoteRepo -notmatch '^/[A-Za-z0-9_./-]+$' -or $Dpi -lt 36 -or $Dpi -gt 600){throw 'Invalid remote configuration or DPI.'}
  $remote='/tmp/thuytrang-win-'+[guid]::NewGuid().ToString('N')
  $sshArgs=@('-o','BatchMode=yes','-o','ConnectTimeout=8','-o','ServerAliveInterval=5','-o','ServerAliveCountMax=3')
  $localStage=Join-Path ([IO.Path]::GetTempPath()) ('thuytrang-transfer-'+[guid]::NewGuid().ToString('N'))
  [void][IO.Directory]::CreateDirectory($localStage)
  try{
   $remoteFiles=@();$manifest=@()
   for($i=0;$i -lt $inputs.Count;$i++){
    $name='input-'+$i.ToString('D4')+[IO.Path]::GetExtension($inputs[$i]).ToLowerInvariant()
    $dest=Join-Path $localStage $name
    [IO.File]::Copy($inputs[$i],$dest)
    $hash=(Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
    if($hash -ne (Get-FileHash -LiteralPath $inputs[$i] -Algorithm SHA256).Hash.ToLowerInvariant()){throw 'Staged source hash mismatch.'}
    $manifest+="$hash  $name";$remoteFiles+=$name
   }
   [IO.File]::WriteAllText((Join-Path $localStage 'sha256.txt'),($manifest -join "`n")+"`n",[Text.UTF8Encoding]::new($false))
   $archive=Join-Path $localStage 'inputs.tar.gz'
   Invoke-CheckedProcess tar.exe (@('-czf',$archive,'-C',$localStage)+$remoteFiles+@('sha256.txt')) 30 | Out-Null
   Invoke-CheckedProcess ssh.exe (@('-n','-T')+$sshArgs+@($HostName,"umask 077; mkdir -m 700 $remote")) 20 | Out-Null
   try {
    Invoke-CheckedProcess scp.exe ($sshArgs+@('-q',$archive,"${HostName}:$remote/inputs.tar.gz")) 60 | Out-Null
    $cmd="tar -xzf inputs.tar.gz && sha256sum -c sha256.txt && timeout 160s python3 $RemoteRepo/scripts/common/export_pdf.py "+($remoteFiles -join ' ')+" --output output.pdf --dpi $Dpi && sha256sum output.pdf > output.sha256"
    $work="cd $remote; ($cmd) > render.log 2>&1; echo `$? > status.tmp; mv status.tmp status"
    try{Invoke-CheckedProcess ssh.exe (@('-n','-T')+$sshArgs+@($HostName,"nohup sh -c '$work' </dev/null >/dev/null 2>&1 &")) 15 | Out-Null}
    catch{Write-Warning "Remote start acknowledgement was not received. Checking for completed result without retrying the job."}
    $deadline=[DateTime]::UtcNow.AddSeconds(185)
    $statusPath=Join-Path $localStage 'status'
    do{
     Start-Sleep -Seconds 2
     try{
      Invoke-CheckedProcess scp.exe ($sshArgs+@('-q',"${HostName}:$remote/status",$statusPath)) 15 | Out-Null
      $status=(Get-Content -LiteralPath $statusPath -Raw).Trim()
     }catch{$status='WAIT'}
     if($status -eq 'WAIT' -and [DateTime]::UtcNow -gt $deadline){throw 'Mares renderer timed out.'}
    }while($status -eq 'WAIT')
    if($status -ne '0'){
     $logPath=Join-Path $localStage 'render.log'
     Invoke-CheckedProcess scp.exe ($sshArgs+@('-q',"${HostName}:$remote/render.log",$logPath)) 20 | Out-Null
     throw "Canonical export failed: $(Get-Content -LiteralPath $logPath -Raw)"
    }
    $hashPath=Join-Path $localStage 'output.sha256'
    Invoke-CheckedProcess scp.exe ($sshArgs+@('-q',"${HostName}:$remote/output.sha256",$hashPath)) 20 | Out-Null
    $expected=(Get-Content -LiteralPath $hashPath -Raw).Split(' ')[0]
    if($expected -notmatch '^[0-9a-f]{64}$'){throw 'Remote PDF hash unavailable.'}
    Invoke-CheckedProcess scp.exe ($sshArgs+@('-q',"${HostName}:$remote/output.pdf",$stage)) 60 | Out-Null
    if((Get-FileHash -LiteralPath $stage -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected){throw 'Downloaded PDF hash mismatch.'}
   }finally{try{Invoke-CheckedProcess ssh.exe (@('-n','-T')+$sshArgs+@($HostName,"if test -f $remote/status; then rm -rf -- $remote; fi")) 15 | Out-Null}catch{Write-Warning "Could not clean QA directory $remote"}}
  }finally{Remove-Item -LiteralPath $localStage -Recurse -Force}
 }
 if(!(Test-Path -LiteralPath $stage -PathType Leaf) -or (Get-Item -LiteralPath $stage).Length -lt 5){throw 'No PDF generated.'}
 $f=[IO.File]::OpenRead($stage);try{$buf=[byte[]]::new(5);[void]$f.Read($buf,0,5);if([Text.Encoding]::ASCII.GetString($buf) -ne '%PDF-'){throw 'Invalid PDF output'}}finally{$f.Dispose()}
 [IO.File]::Move($stage,$out,$Force.IsPresent)
 Get-Item -LiteralPath $out
}finally{if(Test-Path -LiteralPath $stage){Remove-Item -LiteralPath $stage -Force}}
