import unittest
from pathlib import Path

import utils
from shared import ROUTINES


class DisplayNameTest(unittest.TestCase):
  def test_display_name_validation(self):
    with self.assertRaises(ValueError):
      utils.normalize_button_data({"던전": {"A": {"subgroup": "B", "display_name": 1}}})
    normalized = utils.normalize_button_data({"던전": {"A": {"subgroup": "B", "display_name": "  1층  "}}})
    self.assertEqual(normalized["던전"]["A"]["display_name"], "1층")


class ConfiguredDungeonsTest(unittest.TestCase):
  def test_dungeon_schedules_use_level_60_commands(self):
    self.assertEqual(ROUTINES, (
      (("모닝", "09"), ("오전 우편", "10"), ("오후 우편", "14"),
       ("저녁 우편", "18"), ("밤 우편", "22")),
      (("파괴된성채60레벨", "13"), ("격전의섬60레벨", "19"))
    ))

  def test_all_eight_pc_configs_and_dropdowns(self):
    groups = {
      "격전의섬": [f"{n}레벨" for n in (40, 50, 55, 60, 70, 78, 80)],
      "파괴된성채": [f"{n}레벨" for n in (40, 50, 55, 60, 70, 78, 80)],
      "크루마탑": [f"{n}층" for n in (1, 2, 3, 4, 5, 6)],
      "안타라스": [f"{n}층" for n in (1, 4)],
      "상아탑": [f"{n}층" for n in (1, 2, 3)],
      "여명의사원": [f"{n}레벨" for n in (40, 50, 55, 60, 70)],
    }
    expected = {group + label for group, labels in groups.items() for label in labels}
    self.assertEqual(len(expected), 30)
    root = Path(__file__).resolve().parents[1]
    for i in range(1, 9):
      with self.subTest(pc=i):
        data = utils.load_button_json(root / "json_files/PC_buttons" / f"PC{i:02d}_btn.json")
        dungeons = data["던전"]
        self.assertEqual({name for name, cfg in dungeons.items()
                          if cfg.get("subgroup") in groups}, expected)
        for group, labels in groups.items():
          for label in labels:
            cfg = dungeons[group + label]
            self.assertEqual(cfg["display_name"], label)
            self.assertEqual(cfg["subgroup"], group)
            for key in ("x", "y", "xRange", "yRange", "charging"):
              self.assertIs(type(cfg[key]), int)
        self.assertFalse({"격전의섬", "파괴된성채", "크루마탑", "안타라스",
                          "상아탑", "여명의사원"} & dungeons.keys())
        self.assertEqual(dungeons["크루마"]["subgroup"], "레이드")


if __name__ == "__main__":
  unittest.main()
