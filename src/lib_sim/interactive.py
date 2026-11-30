"""Interactive recovery demo; the optional plot renderer is loaded only here."""
import argparse
import json
from pathlib import Path
import random

from . import Scenario, demo

# The Python-generated noise vector preserves the existing seeded RNG contract.
# This browser recurrence is checked against the reference Python simulation.
RECOVERY_JS = """
function recoveryValues(x, noiseVector, challenge, adaptation, noise) {
    let state = 0.2;
    return x.map((t, i) => {
        if (i) {
            const target = t <= 25 ? 0.2 + 0.7 * challenge : 0.2;
            const tau = t <= 25 ? 8 : 27 - 20 * adaptation;
            state += (target - state) * (-Math.expm1(-(t-x[i-1])/tau));
        }
        return Math.min(1, Math.max(0, state + noise * noiseVector[i]));
    });
}
"""

def browser_inputs():
    """Fixed paired time grid and unit noise, from the reference seed."""
    s = Scenario()
    rng = random.Random(s.seed)
    return {"x": [i*s.dt_s for i in range(s.steps+1)],
            "noise": [rng.uniform(-1, 1) for _ in range(s.steps+1)]}

_CONTROLS = """
<section aria-label="Simulation parameters">
<label for="challenge">Challenge <output id="challenge-value"></output></label>
<input id="challenge" type="range" min="0" max="1" step="0.01" value="0.65">
<label for="adaptation">Adaptation <output id="adaptation-value"></output></label>
<input id="adaptation" type="range" min="0" max="1" step="0.01" value="0.8">
<label for="noise">Noise <output id="noise-value"></output></label>
<input id="noise" type="range" min="0" max="1" step="0.01" value="0.03">
<button id="reset-parameters" type="button">Reset parameters</button>
<p id="summary" aria-live="polite"></p>
</section>
"""

_BIND = """
(()=>{
const input = JSON.parse(document.getElementById("recovery-input").textContent);
const ids = ["challenge", "adaptation", "noise"];
const controls = ids.map(id=>document.getElementById(id));
function update(){
    const [challenge, adaptation, noise] = controls.map(c=>Number(c.value));
    ids.forEach((id,i)=>document.getElementById(id+"-value").textContent=controls[i].value);
    const curves = [recoveryValues(input.x,input.noise,challenge,0,noise),
                    recoveryValues(input.x,input.noise,challenge,adaptation,noise)];
    window.dispatchEvent(new CustomEvent("lib-plot:replace-y", {detail: curves}));
    document.getElementById("summary").textContent =
        "Final output: static "+curves[0].at(-1).toFixed(3)+
        "; adaptive "+curves[1].at(-1).toFixed(3);
}
controls.forEach(c=>c.addEventListener("input", update));
document.getElementById("reset-parameters").addEventListener("click",()=>{
    [0.65,0.8,0.03].forEach((value,i)=>controls[i].value=value);
    update();
});
update();
})();
"""

def render_demo():
    """Generate an offline HTML demo using locally installed lib-plot >=0.2."""
    from lib_plot import render_html
    data = demo()
    data["y_range"] = [0, 1]
    page = render_html(data)
    if "lib-plot:replace-y" not in page:
        raise RuntimeError("interactive demo requires lib-plot >=0.2.0")
    encoded = json.dumps(browser_inputs(), allow_nan=False)
    page = page.replace('<div id="chart">', _CONTROLS + '<div id="chart">', 1)
    return page.replace("</html>", '<script type="application/json" id="recovery-input">'+
                        encoded+'</script><script>'+RECOVERY_JS+_BIND+'</script></html>', 1)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(render_demo(), encoding="utf-8")

if __name__ == "__main__":
    main()
