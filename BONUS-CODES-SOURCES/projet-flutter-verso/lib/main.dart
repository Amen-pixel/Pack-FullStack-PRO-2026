// Premier écran Flutter — à copier dans lib/main.dart après `flutter create`.
// Lis-le ligne par ligne : MaterialApp, Scaffold, StatefulWidget, setState,
// ListView.builder, puis la navigation vers l'écran de détail.

import 'package:flutter/material.dart';

void main() => runApp(const MonApp());

class MonApp extends StatelessWidget {
  const MonApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Verso — passages',
      home: EcranPassages(),
    );
  }
}

class Passage {
  const Passage({required this.typeVehicule, required this.vitesseKmh, required this.infraction});
  final String typeVehicule;
  final double vitesseKmh;
  final bool infraction;
}

class EcranPassages extends StatefulWidget {
  const EcranPassages({super.key});

  @override
  State<EcranPassages> createState() => _EcranPassagesState();
}

class _EcranPassagesState extends State<EcranPassages> {
  // TODO: remplacer par un appel à ton API FastAPI (http.get + jsonDecode).
  final List<Passage> _passages = const [
    Passage(typeVehicule: 'Voiture', vitesseKmh: 62, infraction: true),
    Passage(typeVehicule: 'Moto', vitesseKmh: 44, infraction: false),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Passages récents')),
      body: ListView.builder(
        itemCount: _passages.length,
        itemBuilder: (context, index) {
          final p = _passages[index];
          return ListTile(
            leading: Icon(p.infraction ? Icons.warning : Icons.check_circle,
                color: p.infraction ? Colors.red : Colors.green),
            title: Text('${p.typeVehicule} — ${p.vitesseKmh.toStringAsFixed(0)} km/h'),
            subtitle: Text(p.infraction ? 'Infraction' : 'Conforme'),
            onTap: () {
              Navigator.push(
                context,
                MaterialPageRoute(builder: (_) => EcranDetail(passage: p)),
              );
            },
          );
        },
      ),
    );
  }
}

class EcranDetail extends StatelessWidget {
  const EcranDetail({super.key, required this.passage});
  final Passage passage;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Détail du passage')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Text(
          '${passage.typeVehicule} — ${passage.vitesseKmh.toStringAsFixed(0)} km/h\n'
          '${passage.infraction ? "Infraction détectée" : "Conforme"}',
          style: const TextStyle(fontSize: 18),
        ),
      ),
    );
  }
}
