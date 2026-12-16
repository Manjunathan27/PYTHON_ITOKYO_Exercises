equipment_codes={"MIC01","CAM02","TRP03"}
equipment_codes.add("LGT04")
equipment_codes.update(["CSB05","BAT06"])
equipment_codes.remove("CAM02")
equipment_codes.discard("MIX07")
for i in equipment_codes:
    print(i)