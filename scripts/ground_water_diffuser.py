"""Independent removable tank diffuser CAD and transient CFD study."""

from case_studies import video

TITLE = 'Removable tank diffuser and baffle'
DESCRIPTION = ('Watch a FreeCAD installation concept, the axisymmetric mesh, and the first three '
               'seconds of OpenFOAM pressurization in a nearly full air–water tank.')
GALLERY_ID = 'ground-water-diffuser'
URL = f'/AISolutions/{GALLERY_ID}.html'
VIDEO = f'/assets/videos/{GALLERY_ID}.mp4'
POSTER = f'/assets/videos/{GALLERY_ID}-poster.jpg'
MEDIA_LABEL = 'FreeCAD diffuser installation, locally refined mesh, and transient air–water flow contours'


def gallery_card():
    return f'''<article id="{GALLERY_ID}" class="simulation-card filter-item" data-category="Aerospace" data-method="cfd" data-analysis-company-ids="independent-work">
{video(VIDEO, POSTER, MEDIA_LABEL, preload='none', webm=False)}
<div class="card-copy">
<p class="eyebrow">Khani Solutions · Tank pressurization</p>
<h2>{TITLE}</h2>
<p>Follow a radial-port diffuser from assembly and installation through mesh inspection and the first three seconds of a simulated pressurization transient.</p>
<div class="pills"><span>FreeCAD</span><span>OpenFOAM</span><span>Multiphase CFD</span></div>
<p class="study-note">Independent concept study · Air–water surrogate · Locally refined axisymmetric mesh.</p>
</div>
<div class="card-bottom"><a class="text-link" href="{URL}">Watch the film &amp; read the methods →</a></div>
</article>'''


def study_body(intro):
    header = intro('Khani Solutions · Independent engineering', TITLE, DESCRIPTION)
    return header + f'''<section class="wrap case-study" aria-label="Video and simulation notes">
{video(VIDEO, POSTER, MEDIA_LABEL, webm=False)}
<p class="study-note">57-second film · CAD installation and mesh walkthrough followed by the 0–3 s CFD replay.</p>
<div class="study-details-body">
<h2>Design the installation</h2>
<p>A removable radial-port diffuser cartridge fits through the tank connection. The FreeCAD sequence shows its insertion and where the internal baffle sits relative to the diffuser outlets and liquid surface. The hardware is a concept for an independent aerospace tank pressurization study.</p>

<h2>Resolve the diffuser and liquid interface</h2>
<p>The tank starts 95% full in the air–water surrogate model. The OpenFOAM replay uses a fixed, locally refined axisymmetric mesh with 56,465 cells and adaptive time stepping. The model includes wall wetting and Stefan mass transfer. The film moves from local flow around the diffuser and baffle to the tank-scale velocity, temperature, and interface fields.</p>

<h2>Read the early transient</h2>
<p>Over the first three simulated seconds, gas pressure rises from 15.00 to 18.94 psig. The replay records 12.63 m/s peak gas velocity and 3.41 g of modeled net evaporation. Detached interface features represent rings in an axisymmetric model. These observations describe the simulation under its modeled conditions. The geometry, measured response, and pressure-service qualification would need separate engineering verification.</p>
</div>
<div class="actions">
<a class="button secondary" href="{VIDEO}" download>Download the film ↓</a>
<a class="text-link" href="/AISolutions/simulations.html#{GALLERY_ID}">All analysis &amp; modeling →</a>
</div>
</section>'''
