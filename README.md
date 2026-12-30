# LOD Generator for Maya

LOD Generator is a Python tool for Autodesk Maya that creates a chain of LODs for game assets or character models with a few clicks. It is made for game artists and technical artists who want to spend less time duplicating, reducing and naming meshes by hand.

---

## Videos

- Install guide: _add link_
- Overview: _add link_

---

## 🚀 Key Features

### One-Click LOD Chains

- **Generate 2 to 5 LODs:** Duplicates your model and reduces each copy by a different amount. LOD_0 keeps full detail.
- **Automatic naming and grouping:** Meshes are named `ModelName_LOD_0`, `ModelName_LOD_1` and so on, inside `ModelName_LOD_group`.

### Control Over Reduction

- **Base Decimation (%) and Step Input sliders:** Set the starting reduction and how much it changes between levels.
- **Presets:** Changing the number of LODs moves both sliders to a suggested starting point.

### Visual Comparison

- **Side-by-side preview:** LODs are laid out in a row so you can compare them side by side.
- **Triangle count labels:** Each LOD gets a 3D label showing its number and triangle count.
- **Apply:** Removes the labels and stacks the LODs at the world origin.

---

## 🎮 Use Cases in Game Development

- **Faster asset optimisation:** Build a first-pass LOD chain for props and environment assets.
- **Triangle budgets:** Check counts at a glance and adjust before export.
- **Consistent naming:** Keep LOD names uniform across a project.

---

## 🛠️ How to Install

1. Download the zip from the **Releases** page and extract it.
2. Close Maya.
3. Paste the `LOD_Generator` folder and `userSetup.py` into `Documents\maya\scripts`.
4. Open Maya. A **LOD Tools** menu appears in the top menu bar.

**Tested with:** Maya 2026, Windows 11

To uninstall, close Maya and delete the `LOD_Generator` folder and `userSetup.py`.

---

## 📝 How to Use

1. Select one mesh.
2. Open **LOD Tools > LOD Generator**.
3. Choose the **Number of LODs**.
4. Adjust **Base Decimation (%)** and **Step Input** if needed.
5. Click **Generate LOD's**. To try other settings, change the sliders and generate again (keep the target mesh selected).
6. Click **Apply** when you're happy.

---

## ⚠️ Good to Know

- Keep the target mesh selected while using the tool. Only the first selected object is processed.
- Don't close the tool before applying the LOD chain.
- Your original model is moved to the world origin and hidden.
- Generating again replaces the previous LOD group for that model.
- Click **Generate LOD's** before **Apply**, and only click **Apply** once per generation.

---

## ⚡ Plans for Future Improvement

- Batch processing for several models.
- Saving custom slider presets.
- FBX export for game engines.
- Clearer error messages in the tool window.

---

## 🤝 Contributing

Found a bug or have an idea? Open an issue or a pull request.

---

## 📄 License

MIT License

**Author:** Raphael Brown  
**Category:** Game Development
