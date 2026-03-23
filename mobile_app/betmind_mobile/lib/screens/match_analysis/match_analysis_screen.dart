import 'package:flutter/material.dart';

class MatchAnalysisScreen extends StatelessWidget {
  const MatchAnalysisScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("Match Analysis"),
      ),
      body: const Center(
        child: Text(
          "Match Analysis Screen",
          style: TextStyle(fontSize: 22),
        ),
      ),
    );
  }
}