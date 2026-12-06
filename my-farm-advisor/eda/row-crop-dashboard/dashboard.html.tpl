<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Row Crop Intelligence | $county</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#213c32;background:#f5f4ee;font:16px/1.52 Arial,sans-serif}
header{background:#163e33;color:#fff;border-bottom:6px solid #d6ad57}header>div,main,footer{max-width:1150px;margin:auto;padding:26px 32px}
header p{color:#d5e4da;margin:0}h1{font:normal clamp(34px,5vw,65px)/1.05 Georgia,serif;letter-spacing:-.045em;margin:20px 0 12px}
h2{font:normal 28px/1.18 Georgia,serif;margin:0 0 8px;letter-spacing:-.025em}p{margin:8px 0 14px}main{padding-top:24px}.kpis,.split{display:grid;gap:14px}.kpis{grid-template-columns:repeat(3,1fr);margin-bottom:18px}
.kpis div,section{background:white;border:1px solid #d6ded3;border-radius:10px;padding:20px;min-width:0}
.kpis strong{display:block;font:normal 36px/1.15 Georgia,serif}.kpis span,figcaption,small{font-size:14px;color:#425e51}
.split{grid-template-columns:1fr 1fr}section{margin:0 0 16px}.insight{border-left:5px solid #b88e39;background:#fffcf1}.legend{display:flex;gap:14px}.legend i{display:inline-block;width:12px;height:12px;margin-right:5px;border-radius:2px}
figure{margin:15px 0 0}img{width:100%;height:auto}select{padding:7px;border:1px solid #adc2b6;border-radius:4px;color:#163e33}
.season{margin-top:15px}summary{cursor:pointer;color:#205b46;font-weight:bold}.units{font-size:14px;color:#435e50}.js-plotly-plot{min-width:0}footer{font-size:13px;color:#435e50}
@media(max-width:720px){header>div,main,footer{padding:18px 12px}.split{grid-template-columns:1fr}.kpis{gap:5px}.kpis div{padding:10px}.kpis strong{font-size:26px}section{padding:14px}.kpis span{font-size:12px}}
</style><script>$library</script>
<header><div><p>$county, $state &nbsp; / &nbsp; $period</p><h1>Row Crop Intelligence</h1><p>Which fields warrant a closer look at their crop sequence?</p></div></header>
<main><div class="kpis"><div><strong>$count</strong><span>Fields in this grower’s inventory</span></div><div><strong>$hectares ha</strong><span>Total mapped field area</span></div><div><strong>$rate%</strong><span>Maize–soybean switch rate</span></div></div>
<section class="insight"><h2>Where to start</h2><p>$detail. Compare these histories with planting records before deciding which fields merit a rotation review.</p><small>Across the grower, dominant crop switched between corn and soybeans in $switches of $pairs eligible consecutive field-year pairs. This indicator describes crop sequence. Soil condition and yield require separate measurements.</small></section>
<div class="split"><section><h2>Crop sequence by field</h2><p>Read across each row to follow the dominant crop.</p><small class="legend"><span><i style="background:#d89e38"></i>Corn</span><span><i style="background:#387354"></i>Soybeans</span><span><i style="background:#88948e"></i>Other</span></small>$crop</section>
<section><h2>Field size</h2><p>Compare the hectares represented by each crop sequence.</p>$area</section></div>
<section><h2>Growing-season rainfall</h2><p>Seasonal totals ranged from $dry to $wet. Each line represents a NASA POWER climate unit shared by multiple fields. Hover over a point for temperature.</p>$weather<div class="units">$membership</div></section>
<section><h2>Field boundaries</h2><p>Locate the $county panel below. Field numbers match the suffixes in the charts. The map shows the USDA 2023 crop snapshot for all three demonstration growers.</p><figure><img src="$map" alt="USDA CSB 2023 field polygons with county and state context for DeKalb, Story and York"><figcaption>Local UTM projection per county, TIGER 2025 base layer. Gold indicates corn, green soybeans. Map from Assignment 2.</figcaption></figure></section>
$imagery
<section><details><summary>Sources and interpretation</summary><p>USDA Crop Sequence Boundaries identify parcels. Annual USDA Cropland Data Layer classifications determine the dominant crop. The minimum classified share in this grower's field-years is $coverage%. NASA POWER totals cover April 1 through September 30. Climate-unit memberships group matching weather series. The sample represents selected demonstration fields. The switch rate gives each eligible field-year pair equal weight.</p></details></section>
</main><footer>Edwin Eduardo Quintana Salguedo · ELVTR Agricultural Data Analytics</footer>
<script>const picker=document.getElementById('season');if(picker)picker.addEventListener('change',()=>document.querySelectorAll('.season').forEach((img,i)=>{img.hidden=i!==picker.selectedIndex}));</script></html>
