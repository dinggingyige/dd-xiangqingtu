$ErrorActionPreference = 'Stop'
$proj = '0c8b858c-f0f5-4725-bf0f-3aec636ee9cf'
$space = '5eade646-7724-407b-a437-5da6701dee0e'
$svc   = 'd0e361d3-617a-448c-bf56-051b9021bc37'

$nodes = @(
  @{ id='node_rqhgv6f2zm'; tag='01' },
  @{ id='node_6symeex079'; tag='02' },
  @{ id='node_we4bzs7v7z'; tag='06' },
  @{ id='node_bqhvvk5hbz'; tag='07' }
)

foreach ($n in $nodes) {
  Write-Output ("=== run {0} {1} ===" -f $n.tag, $n.id)
  $resp = dreamina-canvas node edit image --project-id $proj --node-id $n.id --mode i2i --model seedream_5.5 --ratio 3:4 --resolution 2K --count 1 --ref "res:$space" --ref "res:$svc" --resource-source "$space@$proj" --resource-source "$svc@$proj" --run --wait --timeout 10m --interval 5s --non-interactive --format json
  $x = $resp | ConvertFrom-Json
  $rid = $x.data.submission.resources[0].resourceId
  Write-Output ("{0} => {1}" -f $n.tag, $rid)
}
