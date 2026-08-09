import func
import numpy as np

LED = {
    "red": {
        "voltage": func.sumres(2, 0.2),
        "current":  [0.015, 0.03]
    },

    "green": {
        "voltage": func.sumres(2.2, 0.2),
        "current":  [0.015, 0.03]
    },

    "blue": {
        "voltage": func.sumres(3.2, 0.2),
        "current":  [0.02, 0.035]
    }
}
