def create_slicer(thickness):
    def slicer(ingredient):
        return f"{ingredient} нарезан кусочками толщиной {thickness} см"

    return slicer

def create_marinator(sauce):
    def marinator(ingredient):
        return f"{ingredient} замаринован в соусе {sauce}"

    return marinator

def create_heater(temperature):
    def heater(ingredient):
        return f"{ingredient} нагрет до {temperature} градусов"

    return heater

def create_pipeline(operations):
    def pipeline(ingredient):
        result = ingredient

        for operation in operations:
            result = operation(result)

        return result

    return pipeline