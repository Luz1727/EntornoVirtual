from flask import Flask, request, jsonify
from flask_cors import CORS
from experta import *

app = Flask(__name__)
CORS(app)

class DiagnosticoEnfermedad(KnowledgeEngine):
    @DefFacts()
    def _initial_action(self):
        
        yield Fact(action="diagnosticar")

    def declare_enfermedad(self, sintomas, enfermedad, recomendacion):
        """Genera reglas dinámicamente (solo a nivel conceptual)."""

   
    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True))
    def combinacion_2_1(self):
        self.declare(Fact(enfermedad="Faringitis infecciosa",
                          recomendacion="Reposo y antitérmicos, consulta médica si persiste."))

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(dificultad_respirar=True))
    def combinacion_2_2(self):
        self.declare(Fact(enfermedad="Infección pulmonar leve",
                          recomendacion="Vigilar síntomas, posible radiografía y control médico."))
        
        

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(fatiga=True))
    def combinacion_2_3(self):
        self.declare(Fact(enfermedad="Mononucleosis",
                          recomendacion="Reposo absoluto, evitar esfuerzo físico, consultar médico."))
        
        
    
    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(dolor_garganta=True))
    def combinacion_2_4(self):
        self.declare(Fact(enfermedad="Faringitis viral ",
                          recomendacion="Reposo, hidratación y analgésicos como paracetamol o ibuprofeno para aliviar la fiebre y el dolor."))
        
        
        
        
    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(congestion_nasal=True))
    def combinacion_2_5(self):
        self.declare(Fact(enfermedad="Gripe (Influenza)",
                      recomendacion="Reposo, líquidos y medicamentos para los síntomas."))
        
        
    @Rule(Fact(action='diagnosticar'),
          Fact(tos=True),
          Fact(dificultad_respirar=True))
    def combinacion_2_6(self):
        self.declare(Fact(enfermedad="Enfermedad pulmonar obstructiva crónica (EPOC)",
                      recomendacion="Consulta médica urgente. Evaluación con espirometría y tratamiento broncodilatador."))
        
        
        
    @Rule(Fact(action='diagnosticar'),
            Fact(tos=True),
            Fact(fatiga=True))
    def combinacion_2_7(self):
        self.declare(Fact(enfermedad="Asma",
                          recomendacion="Uso de inhalador broncodilatador y seguimiento médico."))
        
        
        
    @Rule(Fact(action='diagnosticar'),
      Fact(tos=True),
      Fact(dolor_garganta=True))
    def combinacion_laringitis(self):
        self.declare(Fact(enfermedad="Laringitis aguda",
                      recomendacion="Reposo vocal, hidratación y evitar ambientes irritantes."))
        
        

    @Rule(Fact(action='diagnosticar'),
          Fact(tos=True),
          Fact(congestion_nasal=True))
    def combinacion_2_8(self):
        self.declare(Fact(enfermedad="Rinitis viral",
                          recomendacion="Hidratación, antihistamínicos y reposo."))
        
        
        
    @Rule(Fact(action='diagnosticar'),
      Fact(dificultad_respirar=True),
      Fact(fatiga=True))
    def combinacion_insuficiencia_respiratoria(self):
        self.declare(Fact(enfermedad="Insuficiencia respiratoria leve",
                      recomendacion="Consultar al médico. Se recomienda monitoreo de oxigenación y evaluación clínica."))
        
        
    @Rule(Fact(action='diagnosticar'),
      Fact(dificultad_respirar=True),
      Fact(dolor_garganta=True))
    def combinacion_laringotraqueitis(self):
       self.declare(Fact(enfermedad="Laringotraqueítis",
                      recomendacion="Reposo, líquidos, y evaluación médica para descartar obstrucción de vías respiratorias."))
       
       
    @Rule(Fact(action='diagnosticar'),
      Fact(dificultad_respirar=True),
      Fact(congestion_nasal=True))
    def combinacion_sinusitis_aguda(self):
        self.declare(Fact(enfermedad="Sinusitis aguda",
                      recomendacion="Descongestionantes, vaporizaciones y consulta médica si los síntomas persisten."))
        
    
    @Rule(Fact(action='diagnosticar'),
      Fact(fatiga=True),
      Fact(dolor_garganta=True))
    def combinacion_amigdalitis_viral(self):
        self.declare(Fact(enfermedad="Amigdalitis viral",
                      recomendacion="Gárgaras con agua salina, analgésicos y reposo. Consultar al médico si empeora."))
        
    
    @Rule(Fact(action='diagnosticar'),
      Fact(fatiga=True),
      Fact(congestion_nasal=True))
    def combinacion_resfriado_comun(self):
        self.declare(Fact(enfermedad="Resfriado común",
                      recomendacion="Reposo, líquidos y medicamentos para aliviar los síntomas."))
        

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(dolor_garganta=True),
          Fact(congestion_nasal=True))
    def combinacion_3_1(self):
        self.declare(Fact(enfermedad="Gripe común",
                          recomendacion="Reposo, líquidos y medicamentos para los síntomas."))

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True),
          Fact(fatiga=True))
    def combinacion_3_2(self):
        self.declare(Fact(enfermedad="Influenza tipo A",
                          recomendacion="Evaluación médica, antivirales si se prescribe."))
        

    @Rule(Fact(action='diagnosticar'),
          Fact(tos=True),
          Fact(dificultad_respirar=True),
          Fact(fatiga=True))
    def combinacion_3_3(self):
        self.declare(Fact(enfermedad="Bronquitis aguda",
                          recomendacion="Líquidos, descanso y seguimiento con médico."))

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True),
          Fact(dolor_garganta=True),
          Fact(fatiga=True))
    def combinacion_4_1(self):
        self.declare(Fact(enfermedad="COVID-19 leve",
                          recomendacion="Prueba PCR, aislamiento y tratamiento sintomático."))
    
    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True),
          Fact(dificultad_respirar=True),
          Fact(fatiga=True))
    def combinacion_4_2(self):
        self.declare(Fact(enfermedad="COVID-19 moderado",
                          recomendacion="Aislamiento, seguimiento médico y posible hospitalización."))
        
    @Rule(Fact(action='diagnosticar'),
      Fact(fiebre=True),
      Fact(tos=True),
      Fact(fatiga=True),
      Fact(dolor_garganta=True),
      Fact(congestion_nasal=True))
    def combinacion_influenza_estacional(self):
        self.declare(Fact(enfermedad="Influenza estacional",
                      recomendacion="Reposo, hidratación, antivirales si son prescritos por un médico."))



    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True),
          Fact(dificultad_respirar=True),
          Fact(fatiga=True),
          Fact(dolor_garganta=True))
    def combinacion_5_1(self):
        self.declare(Fact(enfermedad="COVID-19 grave",
                          recomendacion="Urgencia médica, posible hospitalización inmediata."))

    @Rule(Fact(action='diagnosticar'),
          Fact(fiebre=True),
          Fact(tos=True),
          Fact(dificultad_respirar=True),
          Fact(fatiga=True),
          Fact(congestion_nasal=True))
    def combinacion_5_2(self):
        self.declare(Fact(enfermedad="Neumonía",
                       recomendacion="Radiografía de tórax y antibióticos si es bacteriana."))
        
    @Rule(Fact(action='diagnosticar'),
            Fact(fiebre=True),
            Fact(tos=True),
            Fact(dificultad_respirar=True),
            Fact(fatiga=True),
            Fact(congestion_nasal=True),
            Fact(dolor_garganta=True))
    def combinacion_6_1(self):
        self.declare(Fact(enfermedad="COVID-19 severo",
                          recomendacion="Urgencia médica, posible hospitalización inmediata."))
    

    @Rule(Fact(enfermedad=MATCH.e), Fact(recomendacion=MATCH.r))
    def resultado(self, e, r):
        self.resultado = {'enfermedad': e, 'recomendacion': r}


@app.route('/diagnosticar', methods=['POST'])
def diagnosticar():
    data = request.json
    engine = DiagnosticoEnfermedad()
    engine.reset()

    for clave, valor in data.items():
        if valor:
            engine.declare(Fact(**{clave: True}))
    engine.run()

    return jsonify(getattr(engine, 'resultado', {'enfermedad': 'No se pudo diagnosticar', 'recomendacion': 'Consulta a un médico.'}))

@app.route('/recomendar', methods=['POST'])
def recomendar():
    data = request.json
    tipo_piel = data.get('tipo_piel')
    acne = data.get('acne')
    edad = data.get('edad')

    producto = ""
    marca = ""
    descripcion = ""

    if tipo_piel == "grasa" and acne:
        producto = "Gel limpiador facial"
        marca = "Neutrogena"
        descripcion = "Controla el exceso de grasa y reduce el acné."
    elif tipo_piel == "seca":
        producto = "Crema hidratante"
        marca = "CeraVe"
        descripcion = "Hidrata profundamente sin obstruir los poros."
    else:
        producto = "Protector solar"
        marca = "La Roche-Posay"
        descripcion = "Ideal para todo tipo de piel, previene el envejecimiento prematuro."

    return jsonify({
        "producto": producto,
        "marca": marca,
        "descripcion": descripcion
    })

if __name__ == '__main__':
    app.run(debug=True)
