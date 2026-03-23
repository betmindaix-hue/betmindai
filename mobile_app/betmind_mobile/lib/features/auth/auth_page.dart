import 'package:flutter/material.dart';

import 'auth_service.dart';
import '../../main.dart';

class AuthPage extends StatefulWidget {
  const AuthPage({super.key});

  @override
  State<AuthPage> createState() => _AuthPageState();
}

class _AuthPageState extends State<AuthPage> {
  final TextEditingController emailController = TextEditingController();
  final TextEditingController usernameController = TextEditingController();
  final TextEditingController passwordController = TextEditingController();

  bool isLoginMode = true;
  bool isLoading = false;
  String? errorMessage;

  @override
  void dispose() {
    emailController.dispose();
    usernameController.dispose();
    passwordController.dispose();
    super.dispose();
  }

  Future<void> submit() async {
    final email = emailController.text.trim();
    final username = usernameController.text.trim();
    final password = passwordController.text.trim();

    if (email.isEmpty || password.isEmpty) {
      setState(() {
        errorMessage = "Email ve şifre zorunlu.";
      });
      return;
    }

    if (!isLoginMode && username.isEmpty) {
      setState(() {
        errorMessage = "Kullanıcı adı zorunlu.";
      });
      return;
    }

    setState(() {
      isLoading = true;
      errorMessage = null;
    });

    try {
      debugPrint("AUTH SUBMIT: ${isLoginMode ? "login" : "register"} $email");

      if (isLoginMode) {
        await AuthService.login(
          email: email,
          password: password,
        );
      } else {
        await AuthService.register(
          email: email,
          username: username,
          password: password,
        );

        await AuthService.login(
          email: email,
          password: password,
        );
      }

      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(
            isLoginMode ? "Giriş başarılı" : "Kayıt başarılı",
          ),
        ),
      );

      // 🔥 KRİTİK FIX (STACK TEMİZLENİYOR)
      Navigator.pushAndRemoveUntil(
        context,
        MaterialPageRoute(
          builder: (_) => const MainNavigationPage(),
        ),
        (route) => false,
      );
    } catch (e) {
      if (!mounted) return;

      debugPrint("AUTH ERROR: $e");

      String message = e.toString().replaceFirst("Exception: ", "").trim();

      if (message.contains("Invalid credentials")) {
        message = "Email veya şifre yanlış";
      } else if (message.contains("User already exists")) {
        message = "Bu email zaten kayıtlı";
      } else if (message.contains("Failed to fetch") ||
          message.contains("XMLHttpRequest error") ||
          message.contains("Connection refused")) {
        message = "Backend çalışmıyor";
      } else if (message.contains("timeout")) {
        message = "Sunucu cevap vermedi";
      }

      setState(() {
        errorMessage = message;
      });
    } finally {
      if (mounted) {
        setState(() {
          isLoading = false;
        });
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final title = isLoginMode ? "Giriş Yap" : "Kayıt Ol";
    final buttonText = isLoginMode ? "Giriş Yap" : "Kayıt Ol";
    final switchText = isLoginMode
        ? "Hesabın yok mu? Kayıt ol"
        : "Zaten hesabın var mı? Giriş yap";

    return Scaffold(
      appBar: AppBar(
        title: const Text("BetMind AI"),
        centerTitle: true,
      ),
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 420),
            child: Card(
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(18),
              ),
              child: Padding(
                padding: const EdgeInsets.all(20),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(
                      title,
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        fontSize: 24,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 20),
                    TextField(
                      controller: emailController,
                      enabled: !isLoading,
                      decoration: const InputDecoration(
                        labelText: "Email",
                        border: OutlineInputBorder(),
                      ),
                    ),
                    const SizedBox(height: 14),
                    if (!isLoginMode) ...[
                      TextField(
                        controller: usernameController,
                        enabled: !isLoading,
                        decoration: const InputDecoration(
                          labelText: "Kullanıcı Adı",
                          border: OutlineInputBorder(),
                        ),
                      ),
                      const SizedBox(height: 14),
                    ],
                    TextField(
                      controller: passwordController,
                      obscureText: true,
                      enabled: !isLoading,
                      onSubmitted: (_) => isLoading ? null : submit(),
                      decoration: const InputDecoration(
                        labelText: "Şifre",
                        border: OutlineInputBorder(),
                      ),
                    ),
                    const SizedBox(height: 14),
                    if (errorMessage != null) ...[
                      Container(
                        padding: const EdgeInsets.all(12),
                        decoration: BoxDecoration(
                          color: Colors.red.shade50,
                          borderRadius: BorderRadius.circular(12),
                          border: Border.all(color: Colors.red.shade200),
                        ),
                        child: Text(
                          errorMessage!,
                          style: TextStyle(
                            color: Colors.red.shade700,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      ),
                      const SizedBox(height: 14),
                    ],
                    SizedBox(
                      height: 50,
                      child: ElevatedButton(
                        onPressed: isLoading ? null : submit,
                        child: isLoading
                            ? const SizedBox(
                                width: 22,
                                height: 22,
                                child: CircularProgressIndicator(strokeWidth: 2),
                              )
                            : Text(buttonText),
                      ),
                    ),
                    const SizedBox(height: 10),
                    TextButton(
                      onPressed: isLoading
                          ? null
                          : () {
                              setState(() {
                                isLoginMode = !isLoginMode;
                                errorMessage = null;
                              });
                            },
                      child: Text(switchText),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}