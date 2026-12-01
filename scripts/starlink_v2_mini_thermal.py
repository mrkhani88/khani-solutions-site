"""Independent Starlink V2 Mini orbital thermal and bracket design study."""

from case_studies import video


TITLE = 'Starlink V2 Mini thermal design study'
DESCRIPTION = ('A public-reference spacecraft assembly, a six-orbit radiator trade, and a '
               'thermoelastic pointing check for a star-tracker bracket.')
GALLERY_ID = 'starlink-v2-mini-thermal-design'
URL = f'/AISolutions/{GALLERY_ID}.html'
VIDEO = f'/assets/videos/{GALLERY_ID}.mp4'
POSTER = f'/assets/videos/{GALLERY_ID}-poster.jpg'
MEDIA_LABEL = 'Starlink V2 Mini public-reference CAD, Pycanha thermal model, and star-tracker bracket analysis'


def gallery_card():
    return f'''<article id="{GALLERY_ID}" class="simulation-card filter-item" data-category="Aerospace" data-method="systems" data-analysis-company-ids="independent-work">
{video(VIDEO, POSTER, MEDIA_LABEL, preload='none', webm=False)}
<div class="card-copy">
<p class="eyebrow">Khani Solutions · Spacecraft thermal engineering</p>
<h2>{TITLE}</h2>
<p>{DESCRIPTION}</p>
<div class="pills"><span>Blender</span><span>Pycanha</span><span>Thermoelastic FEA</span></div>
<p class="study-note">Independent study using public exterior references and assumed internal layouts, heat loads, and design limits.</p>
</div>
<div class="card-bottom"><a class="text-link" href="{URL}">Watch the film &amp; read the methods →</a></div>
</article>'''


def study_body(intro):
    header = intro('Independent engineering', TITLE, DESCRIPTION)
    return header + f'''<section class="wrap case-study" aria-label="Video and thermal design notes">
{video(VIDEO, POSTER, MEDIA_LABEL, webm=False)}
<div class="study-details-body">
<p class="eyebrow">Khani Solutions | <a href="https://khanisolutions.com/">khanisolutions.com</a></p>
<h2>Spacecraft thermal design from orbit to star-tracker pointing</h2>
<p>For this Starlink V2 Mini study, I built a Blender assembly using public references for the deployable solar wings, Earth-facing phased arrays, gateway reflectors, laser terminals, star trackers, and Hall thruster. The video turns that assembly into a thermal network, compares two radiator layouts, then zooms into a bracket whose thermal distortion affects camera pointing. The internal layout, loads, and design limits are assumptions for this study. <a href="https://www.starlink.com/public-files/BrightnessMitigationBestPracticesSatelliteOperators.pdf#page=4">SpaceX exterior architecture</a></p>

<h2>Orbit and radiator Sun exposure</h2>
<p>I modeled a <strong>525 km circular orbit at 53° inclination</strong>, with a <strong>95-minute period</strong> and about <strong>36 minutes of eclipse</strong> in the zero-beta case. The antenna deck faces Earth while the outward-facing radiator changes angle to the Sun. The plot shows its effective direct-solar view factor, <strong>max(0, cos θ)</strong> in sunlight and zero in eclipse, where θ is measured from the radiator normal. I calculated Earth-reflected sunlight and Earth infrared as separate loads. <a href="https://ntrs.nasa.gov/citations/20205003902/downloads/Introduction%20to%20Orbital%20Mechanics%20and%20Spacecraft%20Attitudes%20for%20Thermal%20Engineers%20CHARTS%20PDF.pdf#page=196">NASA orbital heating reference</a></p>

<h2>One shared radiator and two separate zones in Pycanha</h2>
<p>I connected the RF electronics, flight computer, and power unit to the RF-side tray through their mounting interfaces. The battery core conducts through its case to the battery-side tray. The trays exchange heat through the structure and conduct to the radiators. A <strong>75 W battery heater</strong> switches on at <strong>10°C</strong> and off at <strong>13°C</strong>.</p>
<p>I kept the total radiator area at <strong>3.0 m²</strong>, comparing one shared panel with <strong>2.2 m² for RF and 0.8 m² for the battery</strong>. Over six orbits, the shared panel used <strong>184.5 Wh</strong> of heater energy versus <strong>234.1 Wh</strong> for two zones. Final-orbit RF case peaks were <strong>27.95°C and 28.83°C</strong>, respectively, with similar battery-core temperatures. The dedicated battery radiator ran colder and increased heater demand.</p>

<h2>Star-tracker bracket redesign</h2>
<p>I replaced the solid rib concept with a pocket-milled <strong>6061-T6 triangular gusset</strong> with a <strong>Ø15 mm lightening hole</strong>, <strong>R2 root blends</strong>, and a <strong>4 mm minimum nominal ligament</strong>. I ran both the initial bracket and the gusset through the same <strong>8 W transient heat load</strong> with a <strong>20°C clamped base</strong>. The 3D conduction solution supplied the temperature field for the thermoelastic FEA.</p>
<ul>
<li>Peak temperature <strong>29.49 → 25.83°C</strong></li>
<li>Peak tip displacement <strong>15.05 → 8.79 µm</strong></li>
<li>Peak pointing shift <strong>20.04 → 9.85 µrad</strong>, within the <strong>12 µrad study limit</strong></li>
<li>Gusset mass <strong>289 g</strong>, about <strong>14% lighter</strong> than the previous <strong>336 g solid rib</strong></li>
</ul>
<p>The refined mesh confirmed the pointing result. The video tracks stress at the moving tip and separately marks the peak-stress region near the clamp.</p>

<h2>Pycanha and Thermal Desktop workflows</h2>
<p>Pycanha is an open-source, Python-driven thermal modeling tool. In this study, I scripted the orbit loads, thermostat, and radiator trade, then ran the bracket FEA separately. Ansys Thermal Desktop integrates geometry and thermal modeling in a CAD-based workflow. RadCAD handles radiation exchange and orbital heating, SINDA/FLUINT solves the networks, and FloCAD adds fluid-network modeling. <a href="https://pycanha.readthedocs.io/en/latest/">Pycanha documentation</a> · <a href="https://ansyshelp.ansys.com/public/views/secured/corp/v251/en/ai_sinfo/td_intro.html">Thermal Desktop documentation</a></p>
</div>
<div class="actions">
<a class="button secondary" href="{VIDEO}" download>Download the film ↓</a>
<a class="text-link" href="/AISolutions/simulations.html#{GALLERY_ID}">All analysis &amp; modeling →</a>
</div>
</section>'''
