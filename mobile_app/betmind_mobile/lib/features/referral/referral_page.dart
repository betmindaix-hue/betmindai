import 'package:flutter/material.dart';

class ReferralPage extends StatelessWidget {
  const ReferralPage({super.key});

  @override
  Widget build(BuildContext context) {
    const code = "BETMIND123";

    return Scaffold(
      appBar: AppBar(title: const Text("Refer & Earn")),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          children: [
            const Text("Arkadaşını davet et, premium kazan!"),
            const SizedBox(height: 20),
            SelectableText(code),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () {
                // share logic eklenecek
              },
              child: const Text("Paylaş"),
            )
          ],
        ),
      ),
    );
  }
}