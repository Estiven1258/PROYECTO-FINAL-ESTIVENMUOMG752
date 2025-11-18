class Doctor:
    def __init__(self, nombre: str, dni: str, especialidad: str, hospital=None):
        self.nombre = nombre
        self.dni = dni
        self.especialidad = especialidad
        self.hospital = hospital  # referencia al Hospital
    
    def to_row(self):
        """Retorna los datos del doctor en formato tupla para la tabla"""
        hospital_nombre = self.hospital.nombre if self.hospital else "Sin hospital"
        return (self.nombre, self.dni, self.especialidad, hospital_nombre)


class Hospital:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.doctores = []  # lista de doctores asignados

    def agregar_doctor(self, doctor: Doctor):
        doctor.hospital = self
        self.doctores.append(doctor)