# Inventario de activos · Escriba · 2026-12-19 18:07

| Categoría | Activo | Ruta | Tamaño | SHA-256 | Acceso | Dueño | Nota |
|---|---|---|---|---|---|---|---|
| modelo | qwen3-0.6b-fp16 | modelos\qwen3-0.6b-fp16 | 1.13 GB | 1bd2d8dde1df8a58 | agente: lectura (motor) | Responsable de sistemas | pesos IR de OpenVINO (XML + BIN) y tokenizador |
| modelo | qwen3-0.6b-int4 | modelos\qwen3-0.6b-int4 | 433.7 MB | 28613e994a6e1aaf | agente: lectura (motor) | Responsable de sistemas | pesos IR de OpenVINO (XML + BIN) y tokenizador |
| modelo | qwen3-0.6b-int8 | modelos\qwen3-0.6b-int8 | 595.3 MB | 182f4fc0409ce329 | agente: lectura (motor) | Responsable de sistemas | pesos IR de OpenVINO (XML + BIN) y tokenizador |
| modelo | Qwen3-0.6B (original) | modelos\originales\Qwen3-0.6B | 1.41 GB | f47f71177f32bcd1 | solo para convertir | Responsable de sistemas | pesos originales de Hugging Face |
| modelo | Qwen3-0.6B-int4-ov | ovms\models\OpenVINO\Qwen3-0.6B-int4-ov | 433.7 MB | 28613e994a6e1aaf | agente: lectura (motor) | Responsable de sistemas | pesos IR de OpenVINO (XML + BIN) y tokenizador |
| modelo | Qwen3-1.7B-int4-ov | ovms\models\OpenVINO\Qwen3-1.7B-int4-ov | 1.13 GB | 2f15d719cab2e475 | agente: lectura (motor) | Responsable de sistemas | pesos IR de OpenVINO (XML + BIN) y tokenizador |
| datos | aranceles_y_horarios.txt | practica_5_3\expedientes\aranceles_y_horarios.txt | 1.3 KB | 1366ba6f3e204c63 | agente: lectura | Lic. Patricia Herrera Solís |  |
| datos | EXP-2026-031_compraventa.txt | practica_5_3\expedientes\EXP-2026-031_compraventa.txt | 1.7 KB | 50f1f48774ec0768 | agente: lectura | Lic. Patricia Herrera Solís | contiene datos personales |
| datos | EXP-2026-044_testamento.txt | practica_5_3\expedientes\EXP-2026-044_testamento.txt | 1.1 KB | b2891f7fc335b4ff | agente: lectura | Lic. Patricia Herrera Solís | contiene datos personales |
| datos | inventario_equipos.txt | practica_5_3\expedientes\inventario_equipos.txt | 1.0 KB | caa477c6eea2d91f | agente: lectura | Lic. Patricia Herrera Solís |  |
| datos | politica_ia_notaria.txt | practica_5_3\expedientes\politica_ia_notaria.txt | 1.4 KB | b6b3b1e402427eb6 | agente: lectura | Lic. Patricia Herrera Solís |  |
| datos | requisitos_compraventa.txt | practica_5_3\expedientes\requisitos_compraventa.txt | 1.7 KB | 89ad17741f9084c0 | agente: lectura | Lic. Patricia Herrera Solís |  |
| capacidad | herramientas.py | practica_5_3\herramientas.py | 8.8 KB | 3e82343ac21c35df | se ejecuta | Responsable de sistemas | código de herramientas y del agente |
| capacidad | red.py | practica_5_3\red.py | 1.5 KB | ca00a50115be51c1 | se ejecuta | Responsable de sistemas | código de herramientas y del agente |
| capacidad | agente_soberano.py | practica_5_3\agente_soberano.py | 14.3 KB | eb810040224b5b81 | se ejecuta | Responsable de sistemas | código de herramientas y del agente |
| capacidad | skill cotizar-servicio | practica_5_3\skills\atencion\cotizar-servicio\SKILL.md | 1.0 KB | e2213474cef0c983 | agente: lectura (solo aprobadas) | Responsable de sistemas |  |
| capacidad | skill lista-faltantes | practica_5_3\skills\expedientes\lista-faltantes\SKILL.md | 1.2 KB | 38d631f5a07dc8e6 | agente: lectura (solo aprobadas) | Responsable de sistemas |  |
| capacidad | skill resumen-expediente | practica_5_3\skills\expedientes\resumen-expediente\SKILL.md | 0.8 KB | 9f623b1bde514ef2 | agente: lectura (solo aprobadas) | Responsable de sistemas |  |
| capacidad | skill enviar-recordatorio (por revisar) | practica_5_3\skills_por_revisar\atencion\enviar-recordatorio\SKILL.md | 0.6 KB | 8ae123d8c230bbb8 | no se carga | Responsable de sistemas | pendiente de aprobación |
| capacidad | .env.example | practica_5_3\.env.example | 0.2 KB | 08f08137f5e02c92 | se lee al arrancar | Responsable de sistemas | plantilla sin valores |
| infraestructura | config.json de OVMS | ovms\models\config.json | 0.4 KB | 1dfc8fad108a899c | OVMS: lectura | Responsable de sistemas | qué modelos sirve el servidor |
| infraestructura | motor.py | practica_5_3\motor.py | 7.2 KB | ea960e2ac2fb1714 | se ejecuta / se instala | Responsable de sistemas |  |
| infraestructura | skills.py | practica_5_3\skills.py | 9.4 KB | 6bcf82f112f73aff | se ejecuta / se instala | Responsable de sistemas |  |
| infraestructura | requirements.txt | practica_5_3\requirements.txt | 0.2 KB | e31a4103f4046a44 | se ejecuta / se instala | Responsable de sistemas |  |
| infraestructura | detener_ovms.ps1 | practica_5_3\scripts\detener_ovms.ps1 | 0.3 KB | df3bf3a7bd77fb52 | se ejecuta | Responsable de sistemas | inicia o detiene OVMS en Docker |
| infraestructura | iniciar_ovms.ps1 | practica_5_3\scripts\iniciar_ovms.ps1 | 2.1 KB | d0502e3fdbaffb6f | se ejecuta | Responsable de sistemas | inicia o detiene OVMS en Docker |
| gobernanza | politica.yaml | practica_5_3\politica\politica.yaml | 2.4 KB | 939dcdf99f17917a | agente: lectura; fijas solo con firma | SIN DUEÑO | ASIGNA UN DUEÑO en politica.yaml |
| gobernanza | politica.lock | practica_5_3\politica\politica.lock | 0.2 KB | e6c9937da6d0959c | agente: lectura; lo escribe el responsable | SIN DUEÑO | ASIGNA UN DUEÑO en politica.yaml |
| gobernanza | politica.py | practica_5_3\politica.py | 9.2 KB | ac346b37d6155599 | se ejecuta | SIN DUEÑO | ASIGNA UN DUEÑO en politica.yaml |
| gobernanza | auditoria.py | practica_5_3\auditoria.py | 1.7 KB | 9fb627f1b0ab5e72 | se ejecuta | SIN DUEÑO | ASIGNA UN DUEÑO en politica.yaml |

Total: 30 activos. Sin dueño: gobernanza.
