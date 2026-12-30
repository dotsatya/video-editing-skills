# Motion & Design Pattern 08: Editorial Halftone Split-Portrait · Rolling Sphere · Volumetric Searchlight

Pure visual design, UI layout, transition, 3D/depth, and time-space choreography reference for high-craft monochrome editorial motion essays.

---

## 1. Visual Surfaces & Color Tokens

| Token | Hex / Value | Usage |
| :--- | :--- | :--- |
| **Warm Charcoal-Gray Paper** | `radial-gradient(#E2E0DB 0%, #9E9D98 60%, #52514E 100%)` | Vignetted tactile paper backdrop overlaid with subtle film grain + halftone dot noise. |
| **Dark Pitch Inversion** | `#0A0A0C` | High-contrast tactical dark field with faint chalk/wireframe pitch markings (`rgba(255,255,255,0.14)`). |
| **Hero Coral Accent (Optional Hook)** | `#E06550` | Used selectively on opening callout object (`Shadows` / `Halftone texture` hand-drawn curved arrows) before shifting to pure monochrome. |
| **Pedestal Chalk White** | `#D6D4CF` | Matte circular pedestal ring anchoring the top-down object inside the dark scene. |

---

## 2. Scene-by-Scene Choreography (`14s` Archetype)

1. **Tactile Opener (`0.0s–0.4s`):** Soft coral 3D centerpiece over paper grain framed by curved thin black annotation arrows and clean grotesque labels (`Shadows`, `Halftone texture`).
2. **Octagonal Double-Framed Portrait (`0.5s–2.2s`):** Monochrome high-contrast halftone subject framed inside a crisp beveled octagon with double outline (thick `#FFFFFF` inner + thin `#111113` outer) casting a soft paper shadow.
3. **Vertical Center Split + Triangulation Reveal (`2.5s–4.8s`):**
   - Octagonal portrait slices cleanly down the vertical midline; left and right halves glide outward (`±38%` X).
   - A 3D grayscale brain scales up in the center negative space, tethered to four corners of the split frames by hairline geometric tension lines (`0.75px` `#262626`).
   - Top-center mixed-weight lowercase grotesque statement (`he play with is` light + `mind` heavy `#111113`) fades in with subtle upward drift.
4. **Top-Down Rolling Sphere on Diagonal Line (`5.0s–6.8s`):** Scene transitions cleanly to an overhead view of a glossy grayscale eyeball rolling smoothly from top-left to center along a sharp `45°` ruled line, casting a soft directional ambient shadow across the textured paper.
5. **Hard Dark Inversion + 360° Volumetric Searchlight Beam (`7.0s–13.5s`):**
   - Cuts sharply to top-down dark pitch (`#0A0A0C`); brain sits inside a crisp circular off-white pedestal.
   - A soft-edged translucent **volumetric light cone** sweeps clockwise (`360°` rotation) from the brain edge, revealing dark inverse text inside the illuminated cone (`not only his space`) when passing top-center (`8.5s–9.5s`).
   - Camera pulls smoothly backward (`scale: 1.0 → 0.42`, `ease: power2.inOut`) as the searchlight keeps sweeping, exposing subtle chalk pitch penalty boxes at the top and bottom borders.
