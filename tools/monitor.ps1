# Campiona ogni 5 s finche' Detroit e' aperto (max 3 ore). Sola lettura.
param([string]$Out = ".\monitor-dati")
New-Item -ItemType Directory -Force $Out | Out-Null
$ErrorActionPreference='SilentlyContinue'
$inv=[Globalization.CultureInfo]::InvariantCulture
[Threading.Thread]::CurrentThread.CurrentCulture=$inv
(Get-Process -Id $PID).PriorityClass='BelowNormal'
$cores=[Environment]::ProcessorCount
$sys="$Out\sistema.csv"; $prc="$Out\processi.csv"
'ora,cpu,core_max,ram_libera_mb,gpu,vram_mb,temp,watt,mhz,encoder,limiti,detroit_cpu,detroit_mb' | Set-Content $sys -Encoding ascii
'ora,processo,cpu,mb' | Set-Content $prc -Encoding ascii
$prev=@{}; $tp=Get-Date; $end=(Get-Date).AddHours(3); $miss=0
while((Get-Date) -lt $end -and $miss -lt 3){
  $now=Get-Date; $dt=($now-$tp).TotalSeconds; $cur=@{}; $agg=@{}
  foreach($p in [Diagnostics.Process]::GetProcesses()){
    $c=$null; try{$c=$p.TotalProcessorTime.TotalSeconds}catch{}
    if($c -ne $null){ $k="$($p.Id)|$($p.ProcessName)"; $cur[$k]=$c; if(-not $agg[$p.ProcessName]){$agg[$p.ProcessName]=@(0.0,0.0)}
      if($prev.ContainsKey($k)){$agg[$p.ProcessName][0]+=($c-$prev[$k])/$dt/$cores*100}
      $agg[$p.ProcessName][1]+=$p.WorkingSet64/1MB }
    $p.Dispose() }
  if($agg.ContainsKey('DetroitBecomeHuman')){$miss=0}else{$miss++}
  if($prev.Count){
    $cpu=Get-CimInstance Win32_PerfFormattedData_PerfOS_Processor
    $tot=($cpu|Where-Object Name -eq '_Total').PercentProcessorTime
    $mx=($cpu|Where-Object Name -ne '_Total'|Measure-Object PercentProcessorTime -Maximum).Maximum
    $ram=(Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory).AvailableMBytes
    $g=(nvidia-smi --query-gpu=utilization.gpu,memory.used,temperature.gpu,power.draw,clocks.sm,utilization.encoder,clocks_event_reasons.active --format=csv,noheader,nounits) -replace ' ',''
    $d=$agg['DetroitBecomeHuman']; if(-not $d){$d=@(0,0)}
    $h=$now.ToString('HH:mm:ss')
    "$h,$tot,$mx,$ram,$g,$([math]::Round($d[0],1)),$([int]$d[1])" | Add-Content $sys -Encoding ascii
    $agg.GetEnumerator()|Sort-Object {$_.Value[0]} -Descending|Select-Object -First 10|ForEach-Object {"$h,$($_.Key),$([math]::Round($_.Value[0],1)),$([int]$_.Value[1])"}|Add-Content $prc -Encoding ascii
  }
  $prev=$cur; $tp=$now; Start-Sleep 5 }
"Fine monitoraggio: $(Get-Date -Format T)"
$r=Import-Csv $sys; "Campioni: $($r.Count)"
foreach($c in 'cpu','core_max','ram_libera_mb','gpu','vram_mb','temp','watt','mhz','encoder','detroit_cpu','detroit_mb'){ $m=$r|Measure-Object $c -Average -Minimum -Maximum; "{0}: media {1:n1} min {2} max {3}" -f $c,$m.Average,$m.Minimum,$m.Maximum }
