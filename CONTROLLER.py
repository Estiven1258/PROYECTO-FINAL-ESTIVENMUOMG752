from MODEL import Doctor, Hospital


class Controller:
    def __init__(self):
        # Lista de hospitales existentes
        self.hospitales = []

    # ------------------------------------------------------------------
    #  HOSPITAL
    # ------------------------------------------------------------------
    def crear_hospital(self, nombre_hospital: str):
        """Crea un hospital si no existe y lo retorna."""
        hospital = self.obtener_hospital(nombre_hospital)
        if hospital is None:
            hospital = Hospital(nombre_hospital)
            self.hospitales.append(hospital)
        return hospital

    def obtener_hospital(self, nombre_hospital: str):
        """Busca un hospital por nombre."""
        for h in self.hospitales:
            if h.nombre.lower() == nombre_hospital.lower():
                return h
        return None

    # ------------------------------------------------------------------
    #  DOCTOR
    # ------------------------------------------------------------------
    def crear_doctor(self, nombre, dni, especialidad, nombre_hospital):
        """Crea un doctor y lo asocia al hospital correspondiente."""
        hospital = self.crear_hospital(nombre_hospital)

        doctor = Doctor(nombre, dni, especialidad, hospital)
        hospital.agregar_doctor(doctor)

        return doctor

    # ------------------------------------------------------------------
    #  BUSCAR POR DNI
    # ------------------------------------------------------------------
    def search_by_dni(self, dni: str):
        """
        Retorna una lista de tuplas listas para la tabla:
        (nombre, dni, especialidad, hospital)
        """
        resultados = []

        for hospital in self.hospitales:
            for doctor in hospital.doctores:
                if doctor.dni == dni:
                    resultados.append(doctor.to_row())

        return resultados

    # ------------------------------------------------------------------
    #  OBTENER TODOS LOS DOCTORES
    # ------------------------------------------------------------------
    def obtener_todos(self):
        """
        Retorna todos los doctores en formato tabla.
        """
        resultados = []

        for hospital in self.hospitales:
            for doctor in hospital.doctores:
                resultados.append(doctor.to_row())

        return resultados
