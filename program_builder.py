import workouts
import blocks.base



class TrainingProgram:
    def __init__(self, weeks):
        self.weeks = weeks  # list of lists of Workout objects

    def __repr__(self):
        out = []
        for i, week in enumerate(self.weeks, 1):
            out.append(f"Week {i}:")
            for w in week:
                out.append(f"  - {w}")
        return "\n".join(out)


def build_week(ftp, vo2_intensity, vo2_reps, threshold_specs, z2_duration):
    week = []

    # VO2 session
    week.append(
        workouts.vo2_workout(
            ftp=ftp,
            intensity=vo2_intensity,
            reps=vo2_reps,
            interval=3,
            notes=""
        )
    )

    # Threshold session
    week.append(
        workouts.interval_workout(
            wtype="Threshold",
            ftp=ftp,
            interval_specs=threshold_specs,
            rpe="7.5-8",
            notes=f"{len(threshold_specs)}× threshold"
        )
    )

    # Long Z2
    week.append(
        workouts.zone2_workout(
            ftp=ftp,
            duration=z2_duration,
            notes="Long endurance"
        )
    )

    return week


def build_training_block(ftp, block, num_weeks):
    weeks = []

    vo2_reps_list = block["vo2_reps"]
    vo2_intensity_list = block["vo2_intensity"]
    threshold_list = (block["threshold_progression"])

    z2_list = block["z2_durations"]

    for i in range(num_weeks):
        week = build_week(
            ftp=ftp,
            vo2_intensity=vo2_intensity_list[i],
            vo2_reps=vo2_reps_list[i],
            threshold_specs=threshold_list[i],
            z2_duration=z2_list[i]
        )
        weeks.append(week)

    return TrainingProgram(weeks)


# Example usage
ftp = 240
program1 = build_training_block(ftp, blocks.base.BLOCK_1, 6) 
program2 = build_training_block(ftp, blocks.base.BLOCK_2, 6)

print("\n-----------------------------------14 WEEK FTP BOOSTER PROGRAM---------------------------------------\n")
print(program1)
print("\n ----------- 2 week deload + reactivation\n")
print(program2)
